from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.auth.utils import hash_password, verify_password
from src.auth.models.user import User
from src.auth.schemas.user import UserCreate, UserUpdate
from typing import Optional, List
import uuid


class UserService:
    """Service for handling user operations"""
    
    @staticmethod
    async def get_user_by_id(user_id: uuid.UUID, db: AsyncSession) -> User:
        """
        Get a user by ID.
        """
        result = await db.execute(
            select(User).where(User.user_id == user_id)
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return user
    
    @staticmethod
    async def get_user_by_email(email: str, db: AsyncSession) -> Optional[User]:
        """
        Get a user by email.
        """
        result = await db.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_user_by_username(username: str, db: AsyncSession) -> Optional[User]:
        """
        Get a user by username.
        """
        result = await db.execute(
            select(User).where(User.username == username)
        )
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_all_users(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[User]:
        """
        Get all users with pagination.
        """
        result = await db.execute(
            select(User).offset(skip).limit(limit)
        )
        return result.scalars().all()
    
    @staticmethod
    async def create_user(user_data: UserCreate, db: AsyncSession) -> User:
        """
        Create a new user.
        """
        # Check if email already exists
        existing_user = await UserService.get_user_by_email(user_data.email, db)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # Check if username already exists
        existing_username = await UserService.get_user_by_username(user_data.username, db)
        if existing_username:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already taken"
            )
        
        # Hash password
        hashed_password = hash_password(user_data.password)
        
        # Create new user
        new_user = User(
            email=user_data.email,
            username=user_data.username,
            hashed_password=hashed_password
        )
        
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)
        
        return new_user
    
    @staticmethod
    async def update_user(user_id: uuid.UUID, user_data: UserUpdate, db: AsyncSession) -> User:
        """
        Update an existing user.
        """
        user = await UserService.get_user_by_id(user_id, db)
        
        # Update email if provided
        if user_data.email:
            # Check if email already exists for another user
            existing_user = await UserService.get_user_by_email(user_data.email, db)
            if existing_user and existing_user.user_id != user_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already in use by another user"
                )
            user.email = user_data.email
        
        # Update username if provided
        if user_data.username:
            # Check if username already exists for another user
            existing_username = await UserService.get_user_by_username(user_data.username, db)
            if existing_username and existing_username.user_id != user_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Username already taken by another user"
                )
            user.username = user_data.username
        
        await db.commit()
        await db.refresh(user)
        
        return user
    
    @staticmethod
    async def delete_user(user_id: uuid.UUID, db: AsyncSession) -> None:
        """
        Delete a user (soft delete by setting deleted_at).
        """
        from datetime import datetime, timezone
        
        user = await UserService.get_user_by_id(user_id, db)
        
        # Soft delete
        user.deleted_at = datetime.now(timezone.utc)
        
        await db.commit()

user_service = UserService()