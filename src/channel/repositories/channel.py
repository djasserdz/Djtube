from src.shared.repository import BaseRepository
from src.channel.models.channel import Channel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_ , Sequence
import uuid

class ChannelRepository(BaseRepository[Channel]):
    @staticmethod
    async def get_by_id(
        session : AsyncSession,
        channel_id ,
    )-> Channel | None:
        return await BaseRepository.get(session,Channel,channel_id)

    @staticmethod
    async def get_by_name(
        session : AsyncSession,
        handle : str
    )->Channel | None:
        # Filter out soft-deleted channels
        result = await session.execute(
            select(Channel).where(
                and_(
                    Channel.handle == handle,
                    Channel.deleted_at.is_(None)
                )
            )
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def get_by_user(
        session : AsyncSession,
        user_id
    )->Channel | None:
        """Get channel by user ID (one-to-one relationship)"""
        # Filter out soft-deleted channels
        result = await session.execute(
            select(Channel).where(
                and_(
                    Channel.user_id == user_id,
                    Channel.deleted_at.is_(None)
                )
            )
        )
        return result.scalar_one_or_none()

    @staticmethod
    async def create(
        session : AsyncSession,
        channel : Channel
    )-> Channel:
        return await BaseRepository.create(session,channel)

    @staticmethod
    async def update(session, obj):
         return await BaseRepository.update(session, obj)

    @staticmethod
    async def delete(
            session: AsyncSession,
            channel: Channel,
        ) -> Channel:
            return await BaseRepository.delete(session, channel)

    @staticmethod
    async def search_channels(
        session: AsyncSession,
        query: str,
        skip: int = 0,
        limit: int = 20
    ) -> Sequence[Channel]:
        search_pattern = f"%{query}%"
        result = await session.execute(
            select(Channel).where(
                and_(
                    Channel.deleted_at.is_(None),
                    or_(
                        Channel.handle.ilike(search_pattern),
                        Channel.display_name.ilike(search_pattern)
                    )
                )
            ).offset(skip).limit(limit)
        )
        return result.scalars().all()