from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime

class TokenBase(BaseModel):
    access_token: str = Field(..., description="JWT токен доступа")
    token_type: str = Field(default = "Bearer", description="Тип токена")
    
    model_config = ConfigDict(populate_by_name=True)
    
class TokenData(BaseModel):
    username: Optional[str] = Field(None, description="Имя пользователя")
    user_id: Optional[int] = Field(None, description="ID пользователя")

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"

class RefreshTokenRequest(BaseModel):
    refresh_token: str

class UserBase(BaseModel):
    username: str = Field(...,min_length = 3, max_length = 50, description="Имя пользователя")
    first_name: Optional[str] = Field(None, description="Имя")
    last_name: Optional[str] = Field(None, description="Фамилия")
    
class UserCreate(UserBase):
    password: str = Field(..., description="Пароль пользователя")

class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(None, description="Имя")
    last_name: Optional[str] = Field(None, description="Фамилия")
    password: Optional[str] = Field(None, description="Пароль пользователя")
    
class UserLogin(BaseModel):
    username: str = Field(...,min_length = 3, max_length = 50, description="Имя пользователя")
    password: str = Field(..., description="Пароль пользователя")

class UserResponse(UserBase):
    id: int = Field(..., description="ID пользователя")
    is_active: bool = Field(..., description="Активен ли пользователь")
    is_superuser: bool = Field(..., description="Является ли пользователь суперпользователем")
    created_at: datetime = Field(..., description="Дата и время создания пользователя")
    
    model_config = ConfigDict(from_attributes = True)