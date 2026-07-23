from src.shared.repository import BaseRepository
from src.channel.models.channel import Channel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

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
        result = await session.execute(select(Channel).where(Channel.handle == handle))
        return result.scalar_one_or_none()
    @staticmethod
    async def create(
        session : AsyncSession,
        channel : Channel
    )-> Channel:
        return await BaseRepository.create(session,channel)
    @staticmethod
    async def update(session, obj):
         return await super().update(session, obj)

    @staticmethod
    async def delete(
            session: AsyncSession,
            channel: Channel,
        ) -> Channel:
            return await BaseRepository.delete(session, channel)