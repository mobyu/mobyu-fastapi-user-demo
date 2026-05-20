from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class SendSMSRequest(BaseModel):
    phone: str = Field(..., pattern=r"^1[3-9]\d{9}$", description="手机号")

class RegisterRequest(BaseModel):
    phone: str = Field(..., pattern=r"^1[3-9]\d{9}$")
    code: str = Field(..., min_length=6, max_length=6)
    password: str = Field(..., min_length=6)

class LoginRequest(BaseModel):
    phone: str = Field(..., pattern=r"^1[3-9]\d{9}$")
    password: str

class UserResponse(BaseModel):
    id: int
    phone: str
    created_at: datetime

    class Config:
        from_attributes = True