from src.shared.repository import BaseRepository
from src.video.models.video import Video
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select , and_, or_ , Sequence
import uuid


class VideoRepository(BaseRepository[Video]):
    @staticmethod
    async def get_by_id(
        session : AsyncSession,
        video_id 
    ) -> Video | None:
        return await BaseRepository.get(session,Video,video_id)

    @staticmethod
    async def search(
        session: AsyncSession,
        query: str,
        skip: int = 0,
        limit: int = 20,
    ) -> list[Video]:
    
        search_pattern = f"%{query}%"
    
        result = await session.execute(
            select(Video)
            .where(
                and_(
                    Video.deleted_at.is_(None),
                    Video.is_visible.is_(True),
                    or_(
                        Video.title.ilike(search_pattern),
                        Video.description.ilike(search_pattern),
                    ),
                )
            )
            .order_by(Video.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
    
        return result.scalars().all()
    @staticmethod
    async def upload_video(
        session : AsyncSession,
        video : Video
    )->Video | None:
        return await BaseRepository.create(session,video)
    
    @staticmethod
    async def delete_video(
        session : AsyncSession,
        video_id : uuid.UUID
    ) -> Video | None:
        video = await VideoRepository.get_by_id(session, video_id)
        if video:
            return await BaseRepository.delete(session, video)
        return None