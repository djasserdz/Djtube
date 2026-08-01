import uuid
from datetime import datetime
from sqlalchemy import String , Integer ,func,DateTime,Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import mapped_column, Mapped 
from src.shared.database import Base

class Channel(Base):
    __tablename__ = "channels"
    channel_id : Mapped[uuid.UUID] = mapped_column(PG_UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id : Mapped[uuid.UUID] = mapped_column(PG_UUID(as_uuid=True),unique=True)
    display_name : Mapped[str] = mapped_column(String(100),nullable=False)
    handle : Mapped[str] = mapped_column(String,unique=True,nullable=False,index=True)
    description: Mapped[str | None] = mapped_column(
    Text,
    nullable=True,
)
    avatar_url : Mapped[str | None] = mapped_column(String,nullable=True)
    banner_url : Mapped[str | None] = mapped_column(String,nullable=True)
    n_videos : Mapped[int] = mapped_column(Integer,default=0)
    n_subs : Mapped[int] = mapped_column(Integer,default=0)
    total_views : Mapped[int] = mapped_column(Integer,default=0)
    total_likes : Mapped[int] = mapped_column(Integer,default=0)
    total_comments : Mapped[int] = mapped_column(Integer,default=0)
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
