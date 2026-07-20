from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.auth.utils import hash_password, verify_password
from src.auth.models.user import User
from src.auth.schemas.user import UserCreate, UserUpdate
from src.auth.repositories.user import UserRepository
from src.shared.repository import BaseRepository
from typing import Optional, List
import uuid


class UserService:
    """Service for handling user operations"""
    
    @staticmethod
    async def get_user_by_id(user_id: uuid.UUID, db: AsyncSession) -> User:
        """
        Get a user by ID.
        """
        user = await UserRepository.get_by_id(db, user_id)
        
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
        return await UserRepository.get_by_email(db, email)
    
    @staticmethod
    async def get_user_by_username(username: str, db: AsyncSession) -> Optional[User]:
        """
        Get a user by username.
        """
        return await UserRepository.get_by_username(db, username)
    
    @staticmethod
    async def get_all_users(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[User]:
        """
        Get all users with pagination.
        """
        return await BaseRepository.get_all(db, User, skip=skip, limit=limit)
    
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
        
        return await UserRepository.create(db, new_user)
    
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
        
        return await BaseRepository.update(db, user)
    
    @staticmethod
    async def delete_user(user_id: uuid.UUID, db: AsyncSession) -> User:
        """
        Delete a user (soft delete by setting deleted_at).
        """
        user = await UserService.get_user_by_id(user_id, db)
        return await UserRepository.delete(db, user)
    
    @staticmethod
    async def change_password(user_id: uuid.UUID, old_password: str, new_password: str, db: AsyncSession) -> None:
        """
        Change user password.
        """
        user = await UserService.get_user_by_id(user_id, db)
        
        # Verify old password
        if not verify_password(old_password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Incorrect old password"
            )
        
        # Hash new password
        user.hashed_password = hash_password(new_password)
        
        await BaseRepository.update(db, user)
    
    @staticmethod
    async def deactivate_user(user_id: uuid.UUID, db: AsyncSession) -> User:
        """
        Deactivate a user account.
        """
        user = await UserService.get_user_by_id(user_id, db)
        await UserRepository.delete(db, user)
        return user


# Convenience instance
user_service = UserService()