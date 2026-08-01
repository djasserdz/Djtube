from sqlalchemy.ext.asyncio import AsyncSession
from src.channel.models.channel import Channel
from src.channel.repositories.channel import ChannelRepository
from src.channel.schemas.channel import ChannelCreate, ChannelUpdate
from src.shared.minio import upload_to_minio
from fastapi import File, HTTPException
import uuid
from typing import Optional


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
    async def get_by_user(
        session : AsyncSession,
        user_id: uuid.UUID
    )-> Channel | None:
        """Get channel by user ID (one-to-one relationship)"""
        return await ChannelRepository.get_by_user(session, user_id)
    @staticmethod
    async def create(
        session: AsyncSession,
        channel: ChannelCreate,
        user_id: uuid.UUID,
        banner: Optional[File] = None,
        avatar: Optional[File] = None,
    ):
        # Check if user already has a channel
        existing_channel = await ChannelRepository.get_by_user(session, user_id)
        if existing_channel:
            raise HTTPException(
                status_code=400,
                detail="User already has a channel. You can only create one channel per account."
            )

        # Check if handle is already taken
        existing_handle = await ChannelRepository.get_by_name(session, channel.handle)
        if existing_handle:
            raise HTTPException(
                status_code=400,
                detail=f"Handle '{channel.handle}' is already taken. Please choose another."
            )

        # Upload files to MinIO if provided
        avatar_url = upload_to_minio(avatar, "channels", user_id) if avatar else None
        banner_url = upload_to_minio(banner, "channels", user_id) if banner else None

        new_channel = Channel(
            user_id=user_id,
            display_name=channel.display_name,
            handle=channel.handle,
            description=channel.description,
            avatar_url=avatar_url,
            banner_url=banner_url
        )
        return await ChannelRepository.create(session, new_channel)
    @staticmethod
    async def update(
        session: AsyncSession,
        channel_id: uuid.UUID,
        user_id: uuid.UUID,
        channel_update: ChannelUpdate,
        banner: Optional[File] = None,
        avatar: Optional[File] = None,
    ):
        # Get existing channel
        channel = await ChannelRepository.get_by_id(session, channel_id)
        if not channel:
            raise HTTPException(
                status_code=404,
                detail="Channel not found"
            )

        # Verify ownership
        if channel.user_id != user_id:
            raise HTTPException(
                status_code=403,
                detail="You can only update your own channel"
            )

        if channel_update.handle and channel_update.handle != channel.handle:
            existing_handle = await ChannelRepository.get_by_name(session, channel_update.handle)
            if existing_handle:
                raise HTTPException(
                    status_code=400,
                    detail=f"Handle '{channel_update.handle}' is already taken. Please choose another."
                )

        avatar_url = channel.avatar_url
        banner_url = channel.banner_url

        if avatar:
            avatar_url = upload_to_minio(avatar, "channels", user_id)
        elif channel_update.avatar_url is not None:
            avatar_url = channel_update.avatar_url

        if banner:
            banner_url = upload_to_minio(banner, "channels", user_id)
        elif channel_update.banner_url is not None:
            banner_url = channel_update.banner_url

        if channel_update.display_name is not None:
            channel.display_name = channel_update.display_name
        if channel_update.handle is not None:
            channel.handle = channel_update.handle
        if channel_update.description is not None:
            channel.description = channel_update.description
        if avatar_url is not None:
            channel.avatar_url = avatar_url
        if banner_url is not None:
            channel.banner_url = banner_url

        return await ChannelRepository.update(session, channel)
    @staticmethod
    async def delete(
        session: AsyncSession,
        channel_id: uuid.UUID,
        user_id: uuid.UUID
    )->Channel:
        channel = await ChannelRepository.get_by_id(session, channel_id)
        if not channel:
            raise HTTPException(
                status_code=404,
                detail="Channel not found"
            )

        if channel.user_id != user_id:
            raise HTTPException(
                status_code=403,
                detail="You can only delete your own channels"
            )

        return await ChannelRepository.delete(session, channel)

    @staticmethod
    async def search_channels(
        session: AsyncSession,
        query: str,
        skip: int = 0,
        limit: int = 20
    ) -> list[Channel]:
        """Search channels by handle or display name"""
        if not query or len(query.strip()) < 2:
            return []
        
        return await ChannelRepository.search_channels(session, query.strip(), skip, limit)
    
    @staticmethod
    async def increment_video_count(
        session: AsyncSession,
        channel_id: uuid.UUID
    ):
        """Increment the video count for a channel"""
        channel = await ChannelRepository.get_by_id(session, channel_id)
        if channel:
            channel.n_videos += 1
            await session.commit()
            await session.refresh(channel)
    
    @staticmethod
    async def increment_views(
        session: AsyncSession,
        channel_id: uuid.UUID
    ):
        """Increment the total views for a channel"""
        channel = await ChannelRepository.get_by_id(session, channel_id)
        if channel:
            channel.total_views += 1
            await session.commit()
            await session.refresh(channel)
    
    @staticmethod
    async def increment_likes(
        session: AsyncSession,
        channel_id: uuid.UUID
    ):
        """Increment the total likes for a channel"""
        channel = await ChannelRepository.get_by_id(session, channel_id)
        if channel:
            channel.total_likes += 1
            await session.commit()
            await session.refresh(channel)
    
    @staticmethod
    async def increment_comments(
        session: AsyncSession,
        channel_id: uuid.UUID
    ):
        """Increment the total comments for a channel"""
        channel = await ChannelRepository.get_by_id(session, channel_id)
        if channel:
            channel.total_comments += 1
            await session.commit()
            await session.refresh(channel)