from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, Form
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from src.shared.database import get_db
from src.video.services.video import VideoService
from src.video.schemas.video import VideoUpload, VideoUpdate, VideoResponse, VideoUploadInitiate, VideoUploadInitiateResponse
from src.auth.utils import get_current_user_id
from src.video.models.comments import Comment
import uuid
from typing import Optional
from datetime import datetime, UTC
import os
from src.video.models.video import Video, VideoStatus
from src.video.repositories.video import VideoRepository
from src.channel.services.channel import ChannelService
from src.shared.minio import s3
from fastapi.responses import StreamingResponse
from src.shared.broker import get_channel
import json


router = APIRouter(prefix="/videos", tags=["videos"])

@router.get("/search", response_model=list[VideoResponse])
async def search_videos(
    query: str,
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    """Search videos by title or description"""
    result = await VideoService.search(db, query, skip, limit)
    return result

@router.get("/public", response_model=list[VideoResponse])
async def get_public_videos(
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    """Get all public videos"""
    result = await VideoService.get_all_public(db, skip, limit)
    return result

@router.get("/channel/{channel_id}", response_model=list[VideoResponse])
async def get_videos_by_channel(
    channel_id: uuid.UUID,
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    """Get all videos for a specific channel"""
    result = await VideoService.get_by_channel(db, channel_id, skip, limit)
    return result

@router.get("/channel/{channel_id}/all", response_model=list[VideoResponse])
async def get_all_videos_by_channel(
    channel_id: uuid.UUID,
    db: AsyncSession = Depends(get_db)
):
    """Get all videos for a specific channel (no pagination)"""
    result = await VideoService.get_all_by_channel(db, channel_id)
    return result

@router.get("/{video_id}", response_model=VideoResponse)
async def get_video_by_id(
    video_id: uuid.UUID,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific video by ID"""
    video = await VideoService.get_by_id(db, video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    return video

@router.post("/upload", response_model=VideoResponse)
async def upload_video(
    title: str = Form(...),
    description: str | None = Form(None),
    channel_id: uuid.UUID = Form(...),
    video: UploadFile = File(...),
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Upload a new video (legacy method - uploads directly to backend)"""
    video_data = VideoUpload(
        title=title,
        description=description,
        channel_id=channel_id,
        storage_path=""  # Will be set by service
    )
    
    uploaded_video = await VideoService.upload(db, video_data, video, user_id)
    return uploaded_video

@router.post("/upload/initiate", response_model=VideoUploadInitiateResponse)
async def initiate_video_upload(
    title: str = Form(...),
    description: str | None = Form(None),
    channel_id: uuid.UUID = Form(...),
    file_extension: str = Form(...),
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    video_data = VideoUploadInitiate(
        title=title,
        description=description,
        channel_id=channel_id,
        file_extension=file_extension
    )
    
    result = await VideoService.initiate_upload(db, video_data, file_extension, user_id)
    
    return VideoUploadInitiateResponse(
        video_id=result["video"].video_id,
        upload_url=result["presigned_url"],
        storage_path=result["storage_path"],
        title=result["video"].title,
        description=result["video"].description,
        status=result["video"].status
    )

@router.post("/upload/direct", response_model=VideoResponse)
async def direct_upload_video(
    file: UploadFile = File(...),
    title: str = Form(...),
    description: str = Form(default=""),
    channel_id: str = Form(...),
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    try:
        file_extension = os.path.splitext(file.filename)[1]
        
    
        current_date = datetime.now(UTC).strftime("%Y-%m-%d")
        file_uuid = str(uuid.uuid4())
        storage_path = f"{user_id}/{current_date}/{file_uuid}/original/video{file_extension}"
        
        try:
            from src.shared.minio import s3
            s3.put_object(
                Bucket="videos",
                Key=storage_path,
                Body=await file.read(),
                ContentType=file.content_type
            )
        except Exception as e:
            print(f"MinIO upload error: {e}")
            raise HTTPException(status_code=500, detail="Failed to upload to MinIO")
        
        video_instance = Video(
            title=title,
            description=description,
            channel_id=uuid.UUID(channel_id),
            storage_path=storage_path,
            status=VideoStatus.UPLOADING.value
        )
        
        await VideoRepository.upload_video(db, video_instance)
        await db.commit()
        await db.refresh(video_instance)
        
        video_instance.status = VideoStatus.UPLOADED.value
        await db.commit()
        await db.refresh(video_instance)
        
        # Send message to RabbitMQ for video processing
        task_id = str(uuid.uuid4())
        message = {
            "task_id": task_id,
            "video_id": str(video_instance.video_id)
        }
        
        rabbitmq_channel = get_channel()
        if rabbitmq_channel:
            rabbitmq_channel.basic_publish(
                exchange="",
                routing_key="video_processing",
                body=json.dumps(message).encode()
            )
            print(f"Sent video processing task to RabbitMQ: {task_id}")
        else:
            print("Failed to send video processing task to RabbitMQ")
        
        await ChannelService.increment_video_count(db, video_instance.channel_id)
        
        return VideoResponse.model_validate(video_instance)
    except Exception as e:
        print(f"Direct upload error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{video_id}/complete", response_model=VideoResponse)
async def complete_video_upload(
    video_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Complete video upload - verify file exists and move to PROCESSING status"""
    try:
        video = await VideoService.complete_upload(db, video_id)
        if not video:
            raise HTTPException(status_code=404, detail="Video not found")
        return video
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error completing upload: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/{video_id}", response_model=VideoResponse)
async def update_video(
    video_id: uuid.UUID,
    title: str | None = Form(None),
    description: str | None = Form(None),
    is_visible: bool | None = Form(None),
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Update video metadata"""
    video_update = VideoUpdate(
        title=title,
        description=description,
        is_visible=is_visible
    )
    
    updated_video = await VideoService.update(db, video_id, video_update)
    if not updated_video:
        raise HTTPException(status_code=404, detail="Video not found")
    
    return updated_video

@router.delete("/{video_id}")
async def delete_video(
    video_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Soft delete a video by setting deleted_at timestamp"""
    try:
        deleted_video = await VideoService.delete(db, video_id)
        if not deleted_video:
            raise HTTPException(status_code=404, detail="Video not found")
        return {"message": "Video deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error deleting video: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{video_id}/view")
async def increment_video_view(
    video_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
):
    """Increment video view count"""
    try:
        video = await VideoService.increment_view(db, video_id)
        if not video:
            raise HTTPException(status_code=404, detail="Video not found")
        return {"message": "View counted", "total_views": video.total_views}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error incrementing view: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{video_id}/like")
async def toggle_video_like(
    video_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Toggle like on a video"""
    try:
        result = await VideoService.toggle_like(db, video_id, user_id)
        return result
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error toggling like: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{video_id}/like/status")
async def get_like_status(
    video_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Get current user's like status for a video"""
    try:
        status = await VideoService.get_like_status(db, video_id, user_id)
        return {"liked": status}
    except Exception as e:
        print(f"Error getting like status: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{video_id}/comments")
async def get_video_comments(
    video_id: uuid.UUID,
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """Get comments for a video"""
    try:
        result = await db.execute(
            select(Comment)
            .where(
                Comment.video_id == video_id,
                Comment.deleted_at.is_(None)
            )
            .order_by(Comment.created_at.desc())
            .offset(skip)
            .limit(limit)
        )
        comments = result.scalars().all()
        return comments
    except Exception as e:
        print(f"Error getting comments: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{video_id}/comments")
async def create_comment(
    video_id: uuid.UUID,
    body: str = Form(...),
    parent_id: uuid.UUID | None = Form(None),
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Create a comment on a video"""
    try:
        video = await VideoService.get_by_id(db, video_id)
        if not video:
            raise HTTPException(status_code=404, detail="Video not found")
        
        new_comment = Comment(
            video_id=video_id,
            user_id=user_id,
            parent_id=parent_id,
            body=body
        )
        db.add(new_comment)
        
        video.total_comments += 1
        
        await ChannelService.increment_comments(db, video.channel_id)
        
        await db.commit()
        await db.refresh(new_comment)
        
        return new_comment
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error creating comment: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/comments/{comment_id}/like")
async def toggle_comment_like(
    comment_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Toggle like on a comment"""
    try:
        comment = await db.execute(
            select(Comment).where(
                Comment.comment_id == comment_id,
                Comment.deleted_at.is_(None)
            )
        )
        comment = comment.scalar_one_or_none()
        
        if not comment:
            raise HTTPException(status_code=404, detail="Comment not found")
        
        # Check if user already liked the comment
        existing_reaction = await db.execute(
            select(VideoReaction).where(
                and_(
                    VideoReaction.video_id == comment_id,  # Reuse video_reactions table for comments
                    VideoReaction.user_id == user_id,
                    VideoReaction.deleted_at.is_(None)
                )
            )
        )
        existing_reaction = existing_reaction.scalar_one_or_none()
        
        if existing_reaction:
            # Unlike: soft delete the reaction
            existing_reaction.deleted_at = datetime.now()
            comment.total_likes -= 1
            await db.commit()
            await db.refresh(comment)
            
            return {"message": "Comment unliked", "liked": False, "total_likes": comment.total_likes}
        else:
            # Like: create new reaction
            new_reaction = VideoReaction(
                video_id=comment_id,  # Reuse video_reactions table for comments
                user_id=user_id,
                reaction=True
            )
            db.add(new_reaction)
            comment.total_likes += 1
            await db.commit()
            await db.refresh(comment)
            
            return {"message": "Comment liked", "liked": True, "total_likes": comment.total_likes}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error toggling comment like: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/stream/{user_id}/{date}/{video_uuid}/{file_path:path}")
async def stream_video(
    user_id: str,
    date: str,
    video_uuid: str,
    file_path: str,
):
    """Stream video files from MinIO (HLS manifests and segments)"""
    try:
        # Construct the full object key
        object_key = f"{user_id}/{date}/{video_uuid}/{file_path}"
        
        # Get the object from MinIO
        response = s3.get_object(
            Bucket="videos",
            Key=object_key
        )
        
        # Determine content type based on file extension
        if file_path.endswith('.m3u8'):
            content_type = "application/vnd.apple.mpegurl"
        elif file_path.endswith('.ts'):
            content_type = "video/mp2t"
        elif file_path.endswith('.mp4'):
            content_type = "video/mp4"
        else:
            content_type = response.get("ContentType", "application/octet-stream")
        
        # Stream the response
        return StreamingResponse(
            response["Body"],
            media_type=content_type,
            headers={
                "Cache-Control": "public, max-age=3600",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Methods": "GET, OPTIONS",
                "Access-Control-Allow-Headers": "*"
            }
        )
    except Exception as e:
        print(f"Error streaming video: {e}")
        raise HTTPException(status_code=404, detail="Video file not found")