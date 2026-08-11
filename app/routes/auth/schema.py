from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime


# Request Payload for Registration
class UserRegisterSchema(BaseModel):
    username: str
    email: EmailStr
    password: str


# Request Payload for Login
class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


# Response Model for User Data
class UserResponseSchema(BaseModel):
    id: UUID
    username: str
    email: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True  # Allows converting SQLAlchemy User model into Pydantic


# Response Model for JWT Tokens
class TokenResponseSchema(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


# Request Payload for Refreshing Token
class RefreshTokenRequestSchema(BaseModel):
    refresh_token: str