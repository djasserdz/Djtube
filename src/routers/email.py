from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from src.shared.email import email_client

router = APIRouter()


class EmailRequest(BaseModel):
    to_email: EmailStr
    subject: str
    html_content: str
    text_content: str = None


class VerificationEmailRequest(BaseModel):
    to_email: EmailStr
    verification_link: str


class PasswordResetRequest(BaseModel):
    to_email: EmailStr
    reset_link: str


@router.post("/send")
async def send_email(request: EmailRequest):
    """Send a custom email"""
    success = await email_client.send_email(
        to_email=request.to_email,
        subject=request.subject,
        html_content=request.html_content,
        text_content=request.text_content,
    )
    
    if success:
        return {"message": "Email sent successfully"}
    else:
        raise HTTPException(status_code=500, detail="Failed to send email")


@router.post("/verify")
async def send_verification_email(request: VerificationEmailRequest):
    """Send a verification email"""
    success = await email_client.send_verification_email(
        to_email=request.to_email,
        verification_link=request.verification_link,
    )
    
    if success:
        return {"message": "Verification email sent successfully"}
    else:
        raise HTTPException(status_code=500, detail="Failed to send verification email")


@router.post("/reset-password")
async def send_password_reset_email(request: PasswordResetRequest):
    """Send a password reset email"""
    success = await email_client.send_password_reset_email(
        to_email=request.to_email,
        reset_link=request.reset_link,
    )
    
    if success:
        return {"message": "Password reset email sent successfully"}
    else:
        raise HTTPException(status_code=500, detail="Failed to send password reset email")
