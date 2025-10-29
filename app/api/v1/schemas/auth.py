"""
Authentication schemas
"""
from pydantic import BaseModel, Field, EmailStr
from typing import Optional


class LoginRequest(BaseModel):
    """Login request schema"""
    username: str = Field(..., min_length=3, max_length=80)
    password: str = Field(..., min_length=8)


class LoginResponse(BaseModel):
    """Login response schema"""
    success: bool
    message: str
    data: dict
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenResponse(BaseModel):
    """Token response schema"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class SignupRequest(BaseModel):
    """Signup/Registration request schema"""
    username: str = Field(..., min_length=3, max_length=80)
    email: EmailStr
    password: str = Field(..., min_length=8)
    full_name: str = Field(..., min_length=2, max_length=200)


class SignupResponse(BaseModel):
    """Signup response schema"""
    success: bool
    message: str
    user_id: int


class UserResponse(BaseModel):
    """User response schema"""
    id: int
    username: str
    email: str
    full_name: str
    role: str
    status: str
    created_at: str
    active_tickets: int = 0
    resolved_today: int = 0


class UserApprovalRequest(BaseModel):
    """User approval request schema"""
    status: str = Field(..., pattern="^(approved|rejected)$")
