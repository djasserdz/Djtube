from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime, timedelta
import uuid
import secrets
import hashlib
from datetime import datetime, UTC

from src.auth.models.email import EmailVerificationToken
from src.auth.models.password import PasswordResetToken
from src.auth.schemas.email import EmailVerificationRequest, ResendVerificationEmailRequest
from src.auth.repositories.email import EmailRepository
from src.auth.repositories.user import UserRepository
from src.auth.repositories.password import PasswordRepository
from src.shared.email import email_client
from src.shared.repository import BaseRepository


class EmailService:
    """Service for handling email verification operations"""
    
    @staticmethod
    def generate_token() -> str:
        """Generate a secure random token"""
        return secrets.token_urlsafe(32)
    
    @staticmethod
    def hash_token(token: str) -> str:
        """Hash a token for storage"""
        return hashlib.sha256(token.encode()).hexdigest()
    
    @staticmethod
    def verify_token_hash(token: str, token_hash: str) -> bool:
        """Verify a token against its hash"""
        return hashlib.sha256(token.encode()).hexdigest() == token_hash
    
    @staticmethod
    async def create_verification_token(user_id: uuid.UUID, db: AsyncSession) -> tuple[EmailVerificationToken, str]:
        """
        Create a new email verification token for a user.
        Returns the token record and the raw token.
        """
        raw_token = EmailService.generate_token()
        token_hash = EmailService.hash_token(raw_token)
        
        expires_at = datetime.utcnow() + timedelta(hours=24)
        
        verification_token = EmailVerificationToken(
            user_id=user_id,
            token_hash=token_hash,
            expires_at=expires_at
        )
        
        created_token = await EmailRepository.create_token(db, verification_token)
        return created_token, raw_token
    
    @staticmethod
    async def verify_email_token(token: str, db: AsyncSession) -> dict:
        """
        Verify an email verification token.
        """
        token_hash = EmailService.hash_token(token)
        
        result = await db.execute(
            select(EmailVerificationToken)
            .where(EmailVerificationToken.token_hash == token_hash)
            .where(EmailVerificationToken.deleted_at == None)
        )
        verification_token = result.scalar_one_or_none()
        
        if not verification_token:
            return {
                "success": False,
                "message": "Invalid verification token"
            }
        
        if verification_token.expires_at < datetime.now(UTC):
            await BaseRepository.delete(db, verification_token)
            return {
                "success": False,
                "message": "Verification token has expired"
            }
        
        await BaseRepository.delete(db, verification_token)
        
        from src.auth.models.user import User
        user = await UserRepository.get_by_id(db, verification_token.user_id)
        if user:
            user.email_verified_at = datetime.utcnow()
            await BaseRepository.update(db, user)
        
        return {
            "success": True,
            "message": "Email verified successfully"
        }
    
    @staticmethod
    async def send_verification_email(user_id: uuid.UUID, db: AsyncSession) -> str:
        """
        Send a verification email to a user.
        """
        user = await UserRepository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        verification_token, raw_token = await EmailService.create_verification_token(user_id, db)
        
        verification_link =  f"http://localhost:8000/api/v1/email/verify?token={raw_token}"

        success = await email_client.send_verification_email(
            to_email=user.email,
            verification_link=verification_link
        )
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to send verification email"
            )
        
        return "Verification email sent successfully"
    
    @staticmethod
    async def resend_verification_email(email: str, db: AsyncSession) -> dict:
        """
        Resend a verification email to a user.
        """
        user = await UserRepository.get_by_email(db, email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        if user.email_verified_at:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email is already verified"
            )
        
        # Generate verification token for immediate return
        verification_token, raw_token = await EmailService.create_verification_token(user.user_id, db)
        
        # Create verification link
        verification_link = f"http://localhost:8000/api/v1/email/verify?token={raw_token}"
        
        # Send email
        success = await email_client.send_verification_email(
            to_email=user.email,
            verification_link=verification_link
        )
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to send verification email"
            )
        
        return {
            "message": "Verification email sent successfully",
            "verification_url": verification_link
        }
    
    @staticmethod
    async def send_password_reset_email(user_id: uuid.UUID, db: AsyncSession) -> str:
        """
        Send a password reset email to a user.
        """
        user = await UserRepository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        raw_token = EmailService.generate_token()
        token_hash = EmailService.hash_token(raw_token)
        
        expires_at = datetime.utcnow() + timedelta(hours=1)
        
        reset_token = PasswordResetToken(
            user_id=user_id,
            token_hash=token_hash,
            expires_at=expires_at
        )
        
        await PasswordRepository.create_token(db, reset_token)
        
        reset_link = f"http://localhost:8000/reset-password?token={raw_token}"
        
        success = await email_client.send_password_reset_email(
            to_email=user.email,
            reset_link=reset_link
        )
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to send password reset email"
            )
        
        return "Password reset email sent successfully"


email_service = EmailService()