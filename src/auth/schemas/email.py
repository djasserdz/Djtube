from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
import uuid


class EmailVerificationRequest(BaseModel):
    token: str = Field(min_length=32, max_length=255)


class ResendVerificationEmailRequest(BaseModel):
    email: EmailStr


class EmailVerificationTokenResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    expires_at: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


class VerifyEmailResponse(BaseModel):
    success: bool
    message: str