from fastapi import APIRouter,Depends,UploadFile,File,HTTPException,Form
from sqlalchemy.ext.asyncio import AsyncSession
from src.shared.minio import upload_to_minio,stream_from_minio
from src.shared.database import get_db
from src.channel.services.channel import ChannelService
from src.channel.schemas.channel import ChannelCreate,ChannelResponse
from src.auth.utils import get_current_user_id
import uuid
from typing import Optional

router = APIRouter(prefix="/channel",tags=["channel"])



@router.post('/upload')
async def upload(file : UploadFile = File(...)):
    result =  upload_to_minio(file,"channels")
    if result:
        return {"message" :"Uploaded !","file name": file.filename}
    raise HTTPException(status_code=500,detail="upload failed")
@router.get('/{channel_id}',response_model=ChannelResponse)
async def getByid(
    channel_id : uuid.UUID,
    db : AsyncSession = Depends(get_db)
):
    channel = await ChannelService.get_by_id(db,channel_id)
    return channel



@router.post("/")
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

@router.delete('/{channel_id}')
async def delete(
    channel_id : uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    session : AsyncSession = Depends(get_db)
):
    result = await ChannelService.delete(session, channel_id, user_id)
    return result

@router.get("/file/{bucket}/{file}")
async def get_file(bucket : str , file : str):
    return stream_from_minio(bucket,file)
    




