from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class ChannelCreate(BaseModel):
    display_name: str = Field(..., min_length=3, max_length=100)
    handle: str = Field(..., min_length=3, max_length=30)
    description: str | None = Field(default=None, max_length=1000)


class ChannelUpdate(BaseModel):
    display_name: str | None = Field(default=None, min_length=3, max_length=100)
    handle: str | None = Field(default=None, min_length=3, max_length=30)
    description: str | None = Field(default=None, max_length=1000)
    avatar_url: str | None = None
    banner_url: str | None = None


class ChannelResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    channel_id: UUID
    user_id: UUID

    display_name: str
    handle: str
    description: str | None

    avatar_url: str | None
    banner_url: str | None

    n_videos: int
    n_subs: int

    created_at: datetime
    updated_at: datetime


class ChannelPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    channel_id: UUID

    display_name: str
    handle: str
    description: str | None

    avatar_url: str | None
    banner_url: str | None

    n_videos: int
    n_subs: int