from enum import Enum as PyEnum
from datetime import datetime
import uuid

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


class UserRole(int, PyEnum):
    ADMIN = 1
    NON_ADMIN = 0


class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(
        min_length=3,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$",
    )

    @field_validator("username")
    @classmethod
    def username_lowercase(cls, v: str) -> str:
        return v.lower()


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isupper() for c in v):
            raise ValueError(
                "Password must contain at least one uppercase letter."
            )

        if not any(c.islower() for c in v):
            raise ValueError(
                "Password must contain at least one lowercase letter."
            )

        if not any(c.isdigit() for c in v):
            raise ValueError(
                "Password must contain at least one digit."
            )

        if not any(not c.isalnum() for c in v):
            raise ValueError(
                "Password must contain at least one special character."
            )

        return v


class UserUpdate(BaseModel):
    email: EmailStr | None = None
    username: str | None = Field(
        default=None,
        min_length=3,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$",
    )

    @field_validator("username")
    @classmethod
    def username_lowercase(cls, v: str | None) -> str | None:
        if v is None:
            return None
        return v.lower()


class UserRead(UserBase):
    user_id: uuid.UUID
    role: int
    email_verified_at: datetime | None = None
    created_at: datetime
    updated_at: datetime
    deleted_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)