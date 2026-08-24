import asyncio
import json
import mimetypes
import shutil
import subprocess
import tempfile
import uuid

from pathlib import Path

from src.shared.broker import get_channel
from src.shared.database import async_session_maker
from src.shared.minio import download_from_minio, s3
from src.video.models.video import VideoStatus
from src.video.services.video import VideoService


def get_video_info(ch, method, props, body):
    async def run():
        temp_dir = None

        try:
            message = json.loads(body.decode())

            task_id = message["task_id"]
            video_id = message["video_id"]

            print(f"Received task {task_id} for video {video_id}")

            async with async_session_maker() as db:

                video = await VideoService.get_by_id(
                    db,
                    uuid.UUID(video_id)
                )

                if not video:
                    print(f"Video {video_id} not found")

                    ch.basic_ack(
                        delivery_tag=method.delivery_tag
                    )

                    return

                video.status = VideoStatus.QUEUED.value
                video.processing_progress = 0

                await db.commit()
                await db.refresh(video)

                temp_dir = tempfile.mkdtemp(
                    prefix="video_processing_"
                )

                storage_parts = video.storage_path.split("/")

                user_id = storage_parts[0]
                date = storage_parts[1]
                video_uuid = storage_parts[2]

                extension = Path(video.storage_path).suffix

                input_file = (
                    Path(temp_dir) /
                    f"original{extension}"
                )

                print("Downloading video from MinIO...")

                download_from_minio(
                    video.storage_path,
                    "videos",
                    input_file
                )

                print("Video downloaded!")

                video.status = VideoStatus.PROCESSING.value
                video.processing_progress = 10

                await db.commit()
                await db.refresh(video)

                probe_result = subprocess.run(
                    [
                        "ffprobe",
                        "-v",
                        "error",
                        "-select_streams",
                        "v:0",
                        "-show_entries",
                        "stream=width,height",
                        "-of",
                        "csv=s=x:p=0",
                        str(input_file),
                    ],
                    capture_output=True,
                    text=True,
                    check=True,
                )

                resolution = probe_result.stdout.strip().split("x")

                width = int(resolution[0])
                height = int(resolution[1])

                print(
                    f"Original resolution: "
                    f"{width}x{height}"
                )

                if height >= 720:

                    quality_levels = [
                        (1280, 720, "720p"),
                        (854, 480, "480p"),
                        (640, 360, "360p"),
                        (426, 240, "240p"),
                        (256, 144, "144p"),
                    ]

                elif height >= 480:

                    quality_levels = [
                        (854, 480, "480p"),
                        (640, 360, "360p"),
                        (426, 240, "240p"),
                        (256, 144, "144p"),
                    ]

                elif height >= 360:

                    quality_levels = [
                        (640, 360, "360p"),
                        (426, 240, "240p"),
                        (256, 144, "144p"),
                    ]

                else:

                    quality_levels = [
                        (426, 240, "240p"),
                        (256, 144, "144p"),
                    ]

                hls_dir = Path(temp_dir) / "hls"

                hls_dir.mkdir(exist_ok=True)

                total_quality_levels = len(
                    quality_levels
                )

                for index, (
                    target_width,
                    target_height,
                    quality_name,
                ) in enumerate(quality_levels):

                    print(
                        f"Processing {quality_name}..."
                    )

                    quality_dir = (
                        hls_dir / quality_name
                    )

                    quality_dir.mkdir(
                        exist_ok=True
                    )

                    output_playlist = (
                        quality_dir /
                        f"{quality_name}.m3u8"
                    )

                    segment_filename = (
                        quality_dir /
                        f"{quality_name}_%03d.ts"
                    )

                    subprocess.run(
                        [
                            "ffmpeg",
                            "-i",
                            str(input_file),
                            "-vf",
                            f"scale={target_width}:{target_height}",
                            "-c:a",
                            "aac",
                            "-b:a",
                            "128k",
                            "-c:v",
                            "libx264",
                            "-preset",
                            "medium",
                            "-profile:v",
                            "baseline",
                            "-level",
                            "3.0",
                            "-hls_time",
                            "6",
                            "-hls_playlist_type",
                            "vod",
                            "-hls_segment_filename",
                            str(segment_filename),
                            str(output_playlist),
                        ],
                        check=True,
                        capture_output=True,
                    )

                    print(
                        f"{quality_name} completed"
                    )

                    progress = (
                        20
                        + int(
                            (index + 1)
                            / total_quality_levels
                            * 60
                        )
                    )

                    video.processing_progress = progress

                    await db.commit()
                    await db.refresh(video)



                master_playlist = (
                    hls_dir / "master.m3u8"
                )

                with open(
                    master_playlist,
                    "w"
                ) as f:

                    f.write("#EXTM3U\n")

                    bandwidth_map = {
                        "720p": 2000000,
                        "480p": 1000000,
                        "360p": 600000,
                        "240p": 400000,
                        "144p": 200000,
                    }

                    resolution_map = {
                        "720p": "1280x720",
                        "480p": "854x480",
                        "360p": "640x360",
                        "240p": "426x240",
                        "144p": "256x144",
                    }

                    for (
                        target_width,
                        target_height,
                        quality_name,
                    ) in quality_levels:

                        bandwidth = bandwidth_map.get(
                            quality_name,
                            800000,
                        )

                        resolution = resolution_map.get(
                            quality_name,
                            "640x360",
                        )

                        f.write(
                            "#EXT-X-STREAM-INF:"
                            f"BANDWIDTH={bandwidth},"
                            f"RESOLUTION={resolution},"
                            'CODECS="avc1.42e01e,mp4a.40.2"\n'
                        )

                        f.write(
                            f"{quality_name}/"
                            f"{quality_name}.m3u8\n"
                        )

                print(
                    "HLS processing completed"
                )


                video.processing_progress = 85

                await db.commit()
                await db.refresh(video)



                original_storage_path = (
                    f"{user_id}/{date}/{video_uuid}"
                    "/original/original.mp4"
                )

                content_type = (
                    mimetypes.guess_type(
                        str(input_file)
                    )[0]
                    or "video/mp4"
                )

                with open(
                    input_file,
                    "rb"
                ) as f:

                    s3.upload_fileobj(
                        f,
                        "videos",
                        original_storage_path,
                        ExtraArgs={
                            "ContentType": content_type
                        },
                    )

                print(
                    "Original video uploaded to MinIO"
                )


                processed_storage_path = (
                    f"{user_id}/{date}/{video_uuid}"
                    "/processed"
                )

                with open(
                    master_playlist,
                    "rb"
                ) as f:

                    s3.upload_fileobj(
                        f,
                        "videos",
                        f"{processed_storage_path}/master.m3u8",
                        ExtraArgs={
                            "ContentType":
                                "application/vnd.apple.mpegurl"
                        },
                    )

                for (
                    _,
                    _,
                    quality_name,
                ) in quality_levels:

                    quality_dir = (
                        hls_dir / quality_name
                    )

                    with open(
                        quality_dir /
                        f"{quality_name}.m3u8",
                        "rb",
                    ) as f:

                        s3.upload_fileobj(
                            f,
                            "videos",
                            (
                                f"{processed_storage_path}/"
                                f"{quality_name}/"
                                f"{quality_name}.m3u8"
                            ),
                            ExtraArgs={
                                "ContentType":
                                    "application/vnd.apple.mpegurl"
                            },
                        )

                    for segment_file in (
                        quality_dir.glob("*.ts")
                    ):

                        with open(
                            segment_file,
                            "rb",
                        ) as f:

                            s3.upload_fileobj(
                                f,
                                "videos",
                                (
                                    f"{processed_storage_path}/"
                                    f"{quality_name}/"
                                    f"{segment_file.name}"
                                ),
                                ExtraArgs={
                                    "ContentType":
                                        "video/mp2t"
                                },
                            )

                print(
                    "HLS files uploaded to MinIO"
                )


                video.storage_path = (
                    processed_storage_path
                )

                video.status = (
                    VideoStatus.READY.value
                )

                video.processing_progress = 100

                await db.commit()
                await db.refresh(video)

                print(
                    f"Task {task_id} completed successfully"
                )

                ch.basic_ack(
                    delivery_tag=method.delivery_tag
                )

        except Exception as e:

            print(
                f"Error processing video: {e}"
            )

            try:

                message = json.loads(
                    body.decode()
                )

                video_id = message["video_id"]

                async with async_session_maker() as db:

                    video = await VideoService.get_by_id(
                        db,
                        uuid.UUID(video_id)
                    )

                    if video:

                        video.status = (
                            VideoStatus.FAILED.value
                        )

                        video.processing_progress = 0

                        await db.commit()

            except Exception as db_error:

                print(
                    "Error updating video status "
                    f"to FAILED: {db_error}"
                )

            ch.basic_nack(
                delivery_tag=method.delivery_tag,
                requeue=False,
            )

        finally:

            if temp_dir:

                try:

                    shutil.rmtree(
                        temp_dir
                    )

                    print(
                        f"Cleaned temporary directory: "
                        f"{temp_dir}"
                    )

                except Exception as cleanup_error:

                    print(
                        "Error cleaning temporary "
                        f"directory: {cleanup_error}"
                    )

    asyncio.run(run())



# Get RabbitMQ channel and start consuming
rabbitmq_channel = get_channel()
if rabbitmq_channel:
    rabbitmq_channel.basic_consume(
        queue="video_processing",
        on_message_callback=get_video_info,
        auto_ack=False,
    )

    print("Video worker started")
    rabbitmq_channel.start_consuming()
else:
    print("Failed to connect to RabbitMQ, worker not started")