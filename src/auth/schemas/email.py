from pydantic import BaseModel, Field , EmailStr


class EmailVerificationRequest(BaseModel):
    token: str = Field(min_length=32, max_length=255)


class ResendVerificationEmailRequest(BaseModel):
    email: EmailStr