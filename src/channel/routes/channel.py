from fastapi import APIRouter,Depends,UploadFile,File,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.shared.minio import upload_to_minio,download_from_minio
from src.shared.database import get_db
from src.channel.services.channel import ChannelService
from src.channel.schemas.channel import ChannelCreate,ChannelResponse
from src.auth.utils import get_current_user_id
import uuid

router = APIRouter(prefix="/channel",tags=["channel"])



@router.post('/upload')
async def upload(file : UploadFile = File(...)):
    result =  upload_to_minio(file,"channels")
    if result:
        return {"message" :"Uploaded !","file name": file.filename}
    raise HTTPException(status_code=500,detail="upload failed")
@router.get("/download/{filename}")
async def download(filename : str):
    content = download_from_minio(filename,"channels")
    if content:
        return content
    raise HTTPException(status_code=404,detail="file not found")


@router.get('/{channel_id}',response_model=ChannelResponse)
async def getByid(
    channel_id : uuid.UUID,
    db : AsyncSession = Depends(get_db)
):
    channel = await ChannelService.get_by_id(db,channel_id)
    return channel

@router.post("/", response_model=ChannelResponse)
async def create(
    channel: ChannelCreate,
    user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    created_channel = await ChannelService.create(db, channel, user_id)

    return created_channel

@router.delete('/{channel_id}')
async def delete(
    channel_id : uuid.UUID,
    user_id: uuid.UUID = Depends(get_current_user_id),
    session : AsyncSession = Depends(get_db)
):
    result = await ChannelService.delete(session, channel_id, user_id)
    return result