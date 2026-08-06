from celery import Celery
import asyncio
import os
import uuid
import tempfile
from pathlib import Path
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.video.services.video import VideoService
from src.shared.minio import download_from_minio


DATABASE_URL = (
    f"postgresql+asyncpg://"
    f"{os.getenv('DB_USER', 'postgres')}:"
    f"{os.getenv('DB_PASSWORD', 'postgres')}@"
    f"{os.getenv('DB_HOST', 'localhost')}:"
    f"{os.getenv('DB_PORT', '5432')}/"
    f"{os.getenv('DB_NAME', 'mydb')}"
)

celery = Celery(
    "worker",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0",
)

engine = create_async_engine(DATABASE_URL)


session_factory = async_sessionmaker(
            engine,
            class_=AsyncSession,
            expire_on_commit=False,
        )


@celery.task
def get_video_info(video_id: str):

    async def run():
        async with session_factory() as db:
            video = await VideoService.get_by_id(
                db,
                uuid.UUID(video_id),
            )

            temp_dir = tempfile.mkdtemp(prefix="video_processing_")

            extension = Path(video.storage_path).suffix
            input_file = Path(temp_dir) / f"original{extension}"

            download_from_minio(
                video.storage_path,"videos",input_file
            )

            return {
                "video_id": str(video.video_id),
                "title": video.title,
                "status": video.status,
                "storage_path": video.storage_path,
                "temp_directory": temp_dir,
                "local_file": str(input_file),
            }

    return asyncio.run(run())