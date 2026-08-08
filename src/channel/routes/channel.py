from fastapi import APIRouter,Depends,UploadFile,File,HTTPException,Form
from sqlalchemy.ext.asyncio import AsyncSession
from src.shared.minio import upload_to_minio,stream_from_minio
from src.shared.database import get_db
from src.channel.services.channel import ChannelService
from src.channel.schemas.channel import ChannelCreate,ChannelUpdate,ChannelResponse
from src.auth.utils import get_current_user_id
import uuid
from typing import Optional
from datetime import datetime, UTC

router = APIRouter(prefix="/channel",tags=["channel"])

# Specific routes must come before parameterized routes in FastAPI
@router.get("/search", response_model=list[ChannelResponse])
async def search_channels(
    query: str,
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    """Search channels by handle or display name"""
    result = await ChannelService.search_channels(db, query, skip, limit)
    return result

@router.get('/my-channel', response_model=ChannelResponse)
async def get_my_channel(
    user_id: uuid.UUID = Depends(get_current_user_id),
    db : AsyncSession = Depends(get_db)
):
    channel = await ChannelService.get_by_user(db, user_id)
    if not channel:
        raise HTTPException(status_code=404, detail="You don't have a channel yet")
    return channel

@router.post('/upload')
async def upload(file : UploadFile = File(...), user_id: uuid.UUID = Depends(get_current_user_id)):
    result =  upload_to_minio(file,"channels", user_id)
    if result:
        return {"message" :"Uploaded !","file name": file.filename, "object_name": result, "upload_date": datetime.now(UTC).strftime("%Y-%m-%d")}
    raise HTTPException(status_code=500,detail="upload failed")

@router.get('/handle/{handle}',response_model=ChannelResponse)
async def get_by_handle(
    handle : str,
    db : AsyncSession = Depends(get_db)
):
    channel = await ChannelService.get_by_name(db,handle)
    if not channel:
        raise HTTPException(status_code=404, detail="Channel not found")
    return channel

@router.get('/user/{user_id}',response_model=ChannelResponse)
async def get_by_user(
    user_id : uuid.UUID,
    db : AsyncSession = Depends(get_db)
):
    channel = await ChannelService.get_by_user(db,user_id)
    if not channel:
        raise HTTPException(status_code=404, detail="Channel not found")
    return channel

@router.get('/{channel_id}',response_model=ChannelResponse)
async def get_by_id(
    channel_id : uuid.UUID,
    db : AsyncSession = Depends(get_db)
):
    channel = await ChannelService.get_by_id(db,channel_id)
    if not channel:
        raise HTTPException(status_code=404, detail="Channel not found")
    return channel





@router.post("/", response_model=ChannelResponse)
async def create(
    display_name: str = Form(...),
    handle: str = Form(...),
    description: str | None = Form(None),
    banner: UploadFile = File(None),
    avatar: UploadFile = File(None),
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):

    channel = ChannelCreate(
        display_name=display_name,
        handle=handle,
        description=description,
    )
    created_channel = await ChannelService.create(db, channel, user_id, banner, avatar)

    return created_channel

@router.put('/{channel_id}', response_model=ChannelResponse)
async def update(
    channel_id: uuid.UUID,
    display_name: str | None = Form(None),
    handle: str | None = Form(None),
    description: str | None = Form(None),
    avatar_url: str | None = Form(None),
    banner_url: str | None = Form(None),
    banner: UploadFile = File(None),
    avatar: UploadFile = File(None),
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    channel_update = ChannelUpdate(
        display_name=display_name,
        handle=handle,
        description=description,
        avatar_url=avatar_url,
        banner_url=banner_url
    )

    updated_channel = await ChannelService.update(
        db, channel_id, user_id, channel_update, banner, avatar
    )

    return updated_channel

@router.delete('/{channel_id}')
async def delete(
    channel_id : uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    session : AsyncSession = Depends(get_db)
):
    result = await ChannelService.delete(session, channel_id, user_id)
    return result

@router.get("/file/{bucket}/{file_path:path}")
async def get_file(bucket : str,file_path : str):
    return stream_from_minio(bucket, file_path)

@router.post("/{channel_id}/subscribe")
async def toggle_subscription(
    channel_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Toggle subscription to a channel"""
    try:
        result = await ChannelService.toggle_subscription(db, channel_id, user_id)
        return result
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error toggling subscription: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{channel_id}/subscribe/status")
async def get_subscription_status(
    channel_id: uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Get current user's subscription status for a channel"""
    try:
        status = await ChannelService.get_subscription_status(db, channel_id, user_id)
        return {"subscribed": status}
    except Exception as e:
        print(f"Error getting subscription status: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    




