from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.auth.utils import (
    hash_password, 
    verify_password, 
    validate_email_address,
    create_access_token,
    get_user_from_token,
    ACCESS_TOKEN_EXPIRE_MINUTES
)
from src.auth.models.user import User
from src.auth.schemas.auth import UserRegister, UserLogin
from src.auth.repositories.user import UserRepository
from src.shared.repository import BaseRepository
from src.auth.services.email import EmailService


class AuthService:
    """Service for handling authentication operations"""
    
    @staticmethod
    async def register_user(user_data: UserRegister, db: AsyncSession) -> User:
        """
        Register a new user.
        """
        # Validate email format
        if not validate_email_address(user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid email format"
            )
        
        # Check if user already exists
        existing_user = await UserRepository.get_by_email(db, user_data.email)
        
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # Check if username already exists
        existing_username = await UserRepository.get_by_username(db, user_data.username)
        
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

        
        
        user = await UserRepository.create(db, new_user)

        try:
            await EmailService.send_verification_email(user.user_id,db)
        except Exception:
            # Log the error
            # User was created successfully
            pass
        
        return user
            
    @staticmethod
    async def login_user(login_data: UserLogin, db: AsyncSession) -> dict:
        """
        Login user and return access token.
        """
        # Find user by email
        user = await UserRepository.get_by_email(db, login_data.email)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify password
        if not verify_password(login_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Create access token
        access_token = create_access_token(
            data={"sub": str(user.user_id), "email": user.email}
        )
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
        }
    
    @staticmethod
    async def get_current_user(token: str, db: AsyncSession) -> User:
        """
        Get current authenticated user from token.
        """
        # Verify token and get user info
        user_info = get_user_from_token(token)
        
        if not user_info:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Get user from database
        user = await UserRepository.get_by_id(db, user_info["user_id"])
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return user
    
    @staticmethod
    def verify_token(token: str) -> dict:
        """
        Verify if a token is valid.
        """
        user_info = get_user_from_token(token)
        
        if user_info:
            return {
                "valid": True,
                "user_id": user_info["user_id"],
                "email": user_info["email"],
                "expires_at": user_info["exp"]
            }
        else:
            return {"valid": False}


# Convenience instance
auth_service = AuthService()