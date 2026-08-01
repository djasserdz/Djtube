import uuid
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class VideoBase(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    description: str | None = None


class VideoUpload(VideoBase):
    channel_id: uuid.UUID
    storage_path: str


class VideoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=150)
    description: str | None = None
    is_visible: bool | None = None


class VideoResponse(VideoBase):
    model_config = ConfigDict(from_attributes=True)

    video_id: uuid.UUID
    channel_id: uuid.UUID

    status: int
    is_visible: bool

    storage_path: str
    duration_seconds: int | None

    total_views: int
    total_likes: int
    total_comments: int

    created_at: datetime
    updated_at: datetime
    deleted_at: datetime | None


class VideoUploadInitiate(VideoBase):
    channel_id: uuid.UUID
    file_extension: str


class VideoUploadInitiateResponse(BaseModel):
    video_id: uuid.UUID
    upload_url: str
    storage_path: str
    title: str
    description: str | None
    status: int