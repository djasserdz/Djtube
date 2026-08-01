from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, Form
from sqlalchemy.ext.asyncio import AsyncSession
from src.shared.database import get_db
from src.video.services.video import VideoService
from src.video.schemas.video import VideoUpload, VideoUpdate, VideoResponse, VideoUploadInitiate, VideoUploadInitiateResponse
from src.auth.utils import get_current_user_id
import uuid
from typing import Optional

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
    
    uploaded_video = await VideoService.upload(db, video_data, video)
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
    """Initiate a new video upload and get presigned URL for direct upload to MinIO"""
    video_data = VideoUploadInitiate(
        title=title,
        description=description,
        channel_id=channel_id,
        file_extension=file_extension
    )
    
    result = await VideoService.initiate_upload(db, video_data, file_extension)
    
    return VideoUploadInitiateResponse(
        video_id=result["video"].video_id,
        upload_url=result["presigned_url"],
        storage_path=result["storage_path"],
        title=result["video"].title,
        description=result["video"].description,
        status=result["video"].status
    )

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
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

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