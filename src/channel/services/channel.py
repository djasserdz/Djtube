from sqlalchemy.ext.asyncio import AsyncSession 
from src.channel.models.channel import Channel
from src.channel.repositories.channel import ChannelRepository
from src.channel.schemas.channel import ChannelCreate
import uuid


class ChannelService():
    @staticmethod
    async def get_by_id(
        session : AsyncSession,
        channel_id,
    )->Channel | None:
        return await ChannelRepository.get_by_id(session,channel_id)
    @staticmethod
    async def get_by_name(
        session : AsyncSession,
        handle : str
    )-> Channel | None:
        return await ChannelRepository.get_by_name(session,handle)
    @staticmethod
    async def create(
        session: AsyncSession,
        channel: ChannelCreate,
        user_id: uuid.UUID,
    ):
        new_channel = Channel(
            user_id=user_id,
            display_name=channel.display_name,
            handle=channel.handle,
            description=channel.description,
        )
        return await ChannelRepository.create(session,new_channel)
    @staticmethod
    async def update(
        session : AsyncSession,
        obj
    ):
        return await ChannelRepository.update(session,obj)
    @staticmethod
    async def delete(
        session: AsyncSession,
        channel_id: uuid.UUID,
        user_id: uuid.UUID
    )->Channel:
        channel = await ChannelRepository.get_by_id(session, channel_id)
        if not channel:
            raise ValueError("Channel not found")
        
        if channel.user_id != user_id:
            raise ValueError("You can only delete your own channels")
        
        return await ChannelRepository.delete(session, channel)