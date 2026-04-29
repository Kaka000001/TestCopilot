from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(BaseModel):
    username: str
    password: str
    nickname: Optional[str] = ""
    role: Optional[str] = "tester"


class UserUpdate(BaseModel):
    nickname: Optional[str] = None
    role: Optional[str] = None
    status: Optional[int] = None


class ResetPasswordRequest(BaseModel):
    new_password: str


class UserResponse(BaseModel):
    id: int
    username: str
    nickname: str
    role: str
    status: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
