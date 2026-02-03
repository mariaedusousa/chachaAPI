from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List


# ============ User Schemas ============

class UserBase(BaseModel):
    """Base schema para usuário"""
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr


class UserCreate(UserBase):
    """Schema para criação de usuário"""
    password: str = Field(..., min_length=8)


class UserLogin(BaseModel):
    """Schema para login"""
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    """Schema para atualizar usuário"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None


class UserResponse(UserBase):
    """Schema para resposta de usuário"""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============ Habit Schemas ============

class HabitBase(BaseModel):
    """Base schema para hábito"""
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    frequency: str = Field(..., description="daily, weekly, monthly, etc")
    points: int = Field(default=10, ge=1, le=1000)
    active: bool = Field(default=True)


class HabitCreate(HabitBase):
    """Schema para criação de hábito"""
    pass


class HabitUpdate(BaseModel):
    """Schema para atualizar hábito"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    frequency: Optional[str] = None
    points: Optional[int] = Field(None, ge=1, le=1000)
    active: Optional[bool] = None


class HabitResponse(HabitBase):
    """Schema para resposta de hábito"""
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============ Habit Log Schemas ============

class HabitLogBase(BaseModel):
    """Base schema para log de hábito"""
    completed: bool = Field(default=False)


class HabitLogCreate(HabitLogBase):
    """Schema para criação de log de hábito"""
    pass


class HabitLogUpdate(BaseModel):
    """Schema para atualizar log de hábito"""
    completed: Optional[bool] = None


class HabitLogResponse(HabitLogBase):
    """Schema para resposta de log de hábito"""
    id: int
    habit_id: int
    date: datetime
    
    class Config:
        from_attributes = True


# ============ User Stats Schemas ============

class UserStatsBase(BaseModel):
    """Base schema para estatísticas do usuário"""
    total_points: int = Field(default=0, ge=0)
    level: int = Field(default=1, ge=1)
    streak: int = Field(default=0, ge=0)


class UserStatsResponse(UserStatsBase):
    """Schema para resposta de estatísticas"""
    id: int
    user_id: int
    
    class Config:
        from_attributes = True


# ============ Token Schemas ============

class Token(BaseModel):
    """Schema para resposta de token"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema para dados do token"""
    user_id: Optional[int] = None


# ============ Combined Schemas ============

class HabitWithLogs(HabitResponse):
    """Schema de hábito com seus logs"""
    logs: List[HabitLogResponse] = []


class UserWithStats(UserResponse):
    """Schema de usuário com estatísticas"""
    stats: Optional[UserStatsResponse] = None
    habits: List[HabitResponse] = []