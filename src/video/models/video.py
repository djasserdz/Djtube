import uuid
from datetime import datetime
from enum import IntEnum

from sqlalchemy import DateTime, Integer, String, Text, func, SmallInteger, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.database import Base


class VideoStatus(IntEnum):
    UPLOADING = 0
    UPLOADED = 1
    QUEUED = 2
    PROCESSING = 3
    READY = 4
    FAILED = 5


class Video(Base):
    __tablename__ = "videos"

    video_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
    )

    channel_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=False,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    status: Mapped[int] = mapped_column(
        SmallInteger,
        default=VideoStatus.UPLOADING.value,
        nullable=False,
        index=True,
    )

    # Whether the video is visible to viewers
    is_visible: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
        index=True,
    )

    # Processing progress percentage (0-100)
    processing_progress: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    storage_path: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    duration_seconds: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    total_views: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    total_likes: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    total_comments: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        index=True,
    )