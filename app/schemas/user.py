from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

from app.models.enums import UserRole

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=0, max_length=72)
    role: UserRole = UserRole.user
    is_active: Optional[bool] = True

class UserUpdate(BaseModel):
    is_active: Optional[bool]
    role: Optional[str]

class UserRead(UserBase):
    id: int
    is_active: bool
    role: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserOut(UserBase):
    id: int
    role: UserRole

    class Config:
        from_attributes = True
