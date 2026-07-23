from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.shared.database import get_db
from src.auth.services.user import user_service
from src.auth.services.auth import auth_service
from src.auth.schemas.user import UserCreate, UserUpdate, UserRead
from src.auth.utils import get_current_user_id
from pydantic import BaseModel
from typing import Optional
import uuid

router = APIRouter()


class PasswordChange(BaseModel):
    old_password: str
    new_password: str


@router.get("/", response_model=list[UserRead])
async def get_users(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    """
    Get all users with pagination.
    """
    users = await user_service.get_all_users(db, skip=skip, limit=limit)
    return users


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    """
    Get a specific user by ID.
    """
    user = await user_service.get_user_by_id(user_id, db)
    return user


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    """
    Create a new user.
    """
    user = await user_service.create_user(user_data, db)
    return user


@router.put("/{user_id}", response_model=UserRead)
async def update_user(
    user_id: uuid.UUID, 
    user_data: UserUpdate, 
    current_user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """
    Update a user's information.
    """
    # Verify that the user is updating their own account or is an admin
    current_user = await auth_service.get_current_user(current_user_id, db)
    
    # Only allow users to update their own account unless they're admin
    if current_user.user_id != user_id and current_user.role != 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only update your own account"
        )
    
    user = await user_service.update_user(user_id, user_data, db)
    return user


@router.delete("/{user_id}", response_model=UserRead)
async def delete_user(
    user_id: uuid.UUID, 
    current_user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """
    Delete a user (soft delete).
    """
    # Verify that the user is deleting their own account or is an admin
    current_user = await auth_service.get_current_user(current_user_id, db)
    
    # Only allow users to delete their own account unless they're admin
    if current_user.user_id != user_id and current_user.role != 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only delete your own account"
        )
    
    user = await user_service.delete_user(user_id, db)
    return user


@router.post("/{user_id}/change-password")
async def change_password(
    user_id: uuid.UUID, 
    password_data: PasswordChange, 
    current_user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """
    Change user password.
    """
    # Verify that the user is changing their own password or is an admin
    current_user = await auth_service.get_current_user(current_user_id, db)
    
    # Only allow users to change their own password unless they're admin
    if current_user.user_id != user_id and current_user.role != 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only change your own password"
        )
    
    await user_service.change_password(user_id, password_data.old_password, password_data.new_password, db)
    return {"message": "Password changed successfully"}


@router.post("/{user_id}/deactivate", response_model=UserRead)
async def deactivate_user(
    user_id: uuid.UUID, 
    current_user_id: uuid.UUID = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db)
):
    """
    Deactivate a user account.
    """
    # Only admins can deactivate users
    current_user = await auth_service.get_current_user(current_user_id, db)
    
    if current_user.role != 1:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can deactivate users"
        )
    
    user = await user_service.deactivate_user(user_id, db)
    return user