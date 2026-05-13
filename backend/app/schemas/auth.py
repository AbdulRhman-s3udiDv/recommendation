from __future__ import annotations
from pydantic import BaseModel, EmailStr, field_validator
from app.schemas.user import UserOut


class LoginRequest(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def password_length(cls, v: str) -> str:
        if len(v.encode()) > 72:
            raise ValueError("Password must be 72 characters or fewer")
        return v


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    display_name: str | None = None

    @field_validator("password")
    @classmethod
    def password_length(cls, v: str) -> str:
        if len(v.encode()) > 72:
            raise ValueError("Password must be 72 characters or fewer")
        return v


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserOut | None = None


class TokenData(BaseModel):
    user_id: int | None = None
