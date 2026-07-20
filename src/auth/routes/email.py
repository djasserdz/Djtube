from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database import get_db
from src.auth.services.auth import auth_service
from src.auth.services.user import UserService
from src.auth.services.email import email_service

from src.auth.schemas.email import (
    EmailVerificationRequest,
    ResendVerificationEmailRequest,
)

router = APIRouter(prefix="/email", tags=["Email"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


@router.post(
    "/send-verification",
    status_code=status.HTTP_200_OK,
)
async def send_verification_email(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
):
    """
    Send a verification email to the currently authenticated user.
    """
    current_user = await auth_service.get_current_user(token, db)

    message = await email_service.send_verification_email(
        current_user.user_id,
        db,
    )

    return {"message": message}


@router.post(
    "/resend-verification",
    status_code=status.HTTP_200_OK,
)
async def resend_verification_email(
    request: ResendVerificationEmailRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Resend a verification email.
    """
    message = await email_service.resend_verification_email(
        request.email,
        db,
    )

    return {"message": message}


@router.post(
    "/verify",
    status_code=status.HTTP_200_OK,
)
async def verify_email(
    request: EmailVerificationRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Verify an email address.
    """
    return await email_service.verify_email_token(
        request.token,
        db,
    )




@router.post(
    "/forgot-password",
    status_code=status.HTTP_200_OK,
)
async def forgot_password(
    request: ResendVerificationEmailRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Send a password reset email.
    """

    user = await UserService.get_user_by_email(
        request.email,
        db,
    )

    if user:
        await email_service.send_password_reset_email(
            user.user_id,
            db,
        )

    # Always return success
    return {
        "message": "If an account with that email exists, a password reset email has been sent."
    }