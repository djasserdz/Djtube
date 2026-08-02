from celery import Celery
import asyncio
import os
import uuid

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.video.services.video import VideoService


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

engine = create_async_engine(
            DATABASE_URL,
            echo=False,
        )

session_factory = async_sessionmaker(
            engine,
            class_=AsyncSession,
            expire_on_commit=False,
        )


@celery.task
def get_video_info(video_id: str):

    async def run():
        try:
            async with session_factory() as db:
                video = await VideoService.get_by_id(
                    db,
                    uuid.UUID(video_id),
                )

                return {
                    "video_id": str(video.video_id),
                    "title": video.title,
                    "status": video.status,
                }
        finally:
            await engine.dispose()

    return asyncio.run(run())