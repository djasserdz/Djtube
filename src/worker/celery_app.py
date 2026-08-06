from celery import Celery
import asyncio
import os
import uuid
import tempfile
from pathlib import Path


from src.video.services.video import VideoService
from src.shared.minio import download_from_minio,upload_file_to_minio
from src.shared.database import async_session_maker
import subprocess




celery = Celery(
    "worker",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0",
)





@celery.task
def get_video_info(video_id: str):

    async def run():
        async with async_session_maker() as db:
            video = await VideoService.get_by_id(
                db,
                uuid.UUID(video_id),
            )

            temp_dir = tempfile.mkdtemp(prefix="video_processing_")

            extension = Path(video.storage_path).suffix
            input_file = Path(temp_dir) / f"original{extension}"
            output_file = Path(temp_dir) / "output.mp4"

            print("downloading video from minio")

            download_from_minio(
                video.storage_path,"videos",input_file
            )

            print("video downloaded !")

            subprocess.run([
                "ffmpeg","-stats","-y","-i",str(input_file),"-r","2",str(output_file)
            ],check=True)


            upload_file_to_minio(output_file,"videos","1215365")

            print("\n Upload to minio completed")
             

            return {
                "status " : "video processed completed !"
            }

    return asyncio.run(run())