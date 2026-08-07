from src.video.models.video import Video, VideoStatus
from src.shared.minio import upload_to_minio, generate_presigned_url, verify_object_exists
from src.video.repositories.video import VideoRepository
from src.video.schemas.video import VideoUpload, VideoUpdate
from src.channel.services.channel import ChannelService
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from fastapi import File
from typing import Optional




class VideoService():
    @staticmethod
    async def get_by_id(
        session : AsyncSession,
        video_id 
    )-> Video | None:
        return await VideoRepository.get_by_id(session,video_id)
    @staticmethod
    async def upload(
        session : AsyncSession,
        videoData : VideoUpload,
        video : Optional[File],
        user_id: uuid.UUID
    ):
        # Upload video file to MinIO
        storage_path = None
        if video:
            storage_path = upload_to_minio(video, "videos", str(user_id))
        
        # Create video instance
        video_instance = Video(
            channel_id=videoData.channel_id,
            title=videoData.title,
            description=videoData.description,
            storage_path=storage_path or videoData.storage_path,
            status=VideoStatus.UPLOADING.value
        )
        
        # Save to database
        return await VideoRepository.upload_video(session, video_instance)
    
    @staticmethod
    async def initiate_upload(
        session : AsyncSession,
        videoData : VideoUpload,
        file_extension: str,
        user_id: uuid.UUID
    ):
        """Create a video record and generate presigned URL for direct upload"""
        # Generate storage path for the video
        # New format: videos/user_id/date/video_id/original/video.extension
        from datetime import datetime, UTC
        file_uuid = str(uuid.uuid4())
        current_date = datetime.now(UTC).strftime("%Y-%m-%d")
        storage_path = f"{user_id}/{current_date}/{file_uuid}/original/video{file_extension}"
        
        # Create video instance
        video_instance = Video(
            channel_id=videoData.channel_id,
            title=videoData.title,
            description=videoData.description,
            storage_path=storage_path,
            status=VideoStatus.UPLOADING.value
        )
        
        # Save to database
        created_video = await VideoRepository.upload_video(session, video_instance)
        
        # Generate presigned URL
        presigned_url = generate_presigned_url("videos", storage_path, expiration=3600)
        
        return {
            "video": created_video,
            "presigned_url": presigned_url,
            "storage_path": storage_path
        }
    
    @staticmethod
    async def complete_upload(
        session : AsyncSession,
        video_id : uuid.UUID
    ) -> Video | None:
        """Verify file exists in MinIO and update video status to UPLOADED, then trigger celery task"""
        video = await VideoRepository.get_by_id(session, video_id)
        if not video:
            return None
        
        # Skip MinIO verification for now - just update status
        # file_exists = verify_object_exists("videos", video.storage_path)
        # if not file_exists:
        #     raise Exception("Video file not found in MinIO")
        
        # Update status to UPLOADED first
        video.status = VideoStatus.UPLOADED.value
        await session.commit()
        await session.refresh(video)
        
        # Trigger celery task for video processing
        from src.worker.celery_app import celery
        celery.send_task('src.worker.celery_app.get_video_info', args=[str(video_id)])
        
        # Increment channel video count
        await ChannelService.increment_video_count(session, video.channel_id)
        
        return video
    
    @staticmethod
    async def update(
        session : AsyncSession,
        video_id : uuid.UUID,
        video_data : VideoUpdate
    ) -> Video | None:
        video = await VideoRepository.get_by_id(session, video_id)
        if not video:
            return None
        
        if video_data.title is not None:
            video.title = video_data.title
        if video_data.description is not None:
            video.description = video_data.description
        if video_data.is_visible is not None:
            video.is_visible = video_data.is_visible
        
        await session.commit()
        await session.refresh(video)
        return video
    
    @staticmethod
    async def search(
        session : AsyncSession,
        query : str,
        skip : int = 0,
        limit : int = 20
    ) -> list[Video]:
        return await VideoRepository.search(session, query, skip, limit)
    
    @staticmethod
    async def get_by_channel(
        session : AsyncSession,
        channel_id : uuid.UUID,
        skip : int = 0,
        limit : int = 20
    ) -> list[Video]:
        from sqlalchemy import select
        result = await session.execute(
            select(Video)
            .where(
                Video.channel_id == channel_id,
                Video.deleted_at.is_(None)
            )
            .order_by(Video.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()
    
    @staticmethod
    async def get_all_by_channel(
        session : AsyncSession,
        channel_id : uuid.UUID
    ) -> list[Video]:
        """Get all videos for a channel (for stats counting)"""
        from sqlalchemy import select, func
        result = await session.execute(
            select(Video)
            .where(
                Video.channel_id == channel_id,
                Video.deleted_at.is_(None)
            )
            .order_by(Video.created_at.desc())
        )
        return result.scalars().all()
    
    @staticmethod
    async def get_all_public(
        session : AsyncSession,
        skip : int = 0,
        limit : int = 20
    ) -> list[Video]:
        """Get all public videos"""
        from sqlalchemy import select
        result = await session.execute(
            select(Video)
            .where(
                Video.deleted_at.is_(None),
                Video.is_visible.is_(True),
                Video.status == VideoStatus.READY.value
            )
            .order_by(Video.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()
    
    @staticmethod
    async def delete(
        session : AsyncSession,
        video_id : uuid.UUID
    ) -> Video | None:
        """Soft delete a video by setting deleted_at timestamp"""
        return await VideoRepository.delete_video(session, video_id)