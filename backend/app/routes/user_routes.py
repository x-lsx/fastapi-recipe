from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.database import get_db
from ..services.user_service import UserService
from ..schemas.user import UserResponse, UserCreate, UserLogin, UserUpdate, TokenResponse
from ..utils.dependencies import get_current_user
# from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/api/users", tags=["users"])


@router.post("/login", response_model=TokenResponse)
async def login(user_data: UserLogin, db: AsyncSession = Depends(get_db)
):
    service = UserService(db)
    return await service.login_user(user_data)

@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    return await service.register_user(user_data)

@router.get("/profile", response_model=UserResponse)
async def read_current_user(current_user=Depends(get_current_user)):
    """Получение данных текущего пользователя"""
    return current_user

@router.get("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    return await service.get_user_by_id(user_id)


# @router.get("/profile", response_model=UserResponse, status_code=status.HTTP_200_OK)
# async def get_profile(current_user = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
#     service = UserService(db)
#     return await service.get_user_by_id(current_user.id)

