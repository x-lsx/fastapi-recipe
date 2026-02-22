from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List


from ..schemas.user import UserCreate, UserUpdate, UserResponse, UserLogin
from ..repositories.user_repository import UserRepository
from ..utils.security import hashed_password, verify_password
from ..utils.jwt_manager import create_access_token, create_refresh_token


class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.user_repository = UserRepository(db)

    async def register_user(self, user_data: UserCreate) -> dict:
        username_exists = await self.user_repository.get_by_username(user_data.username)
        if username_exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Имя пользователя уже занято")
        user_dict = user_data.model_dump(exclude={"password"})
        user_dict["hashed_password"] = hashed_password(user_data.password)
        new_user = await self.user_repository.create(user_dict)
        token = create_access_token(
            data={"sub": new_user.username, "user_id": new_user.id})
        refresh_token= create_refresh_token(
            data={"sub": new_user.username, "user_id": new_user.id})
        return {"access_token": token, "refresh_token": refresh_token, "token_type": "Bearer"}

    async def login_user(self, user_data: UserLogin) -> str:
        user = await self.user_repository.get_by_username(user_data.username)
        if not user or not verify_password(user_data.password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail="Неверное имя пользователя или пароль")

        token = create_access_token(
            data={"sub": user.username, "user_id": user.id})
        refresh_token = create_refresh_token(
            data={"sub": user.username, "user_id": user.id})
        return {"access_token": token, "refresh_token": refresh_token, "token_type": "Bearer"}

    async def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        user = await self.user_repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Пользователь не найден")
        updated_data = user_data.model_dump(exclude_unset=True)

        if "password" in updated_data:
            updated_data["hashed_password"] = hashed_password(
                updated_data.pop("password"))

        updated_user = await self.user_repository.update(user_id, updated_data)
        return UserResponse.model_validate(updated_user)

    async def get_user_by_id(self, user_id: int) -> UserResponse:
        user = await self.user_repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Пользователь не найден")
        return UserResponse.model_validate(user)

    async def get_user_by_username(self, username: str) -> UserResponse:
        user = await self.user_repository.get_by_username(username)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Пользователь не найден")
        return UserResponse.model_validate(user)

    async def get_all_users(self) -> List[UserResponse]:
        users = await self.user_repository.get_all()
        if not users:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Пользователи не найдены")
        return [UserResponse.model_validate(user) for user in users]
    

