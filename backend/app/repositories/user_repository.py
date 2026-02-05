from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models.user import User

class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Возвращает пользователя по его ID."""
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()
    
    async def get_by_username(self, username: str) -> Optional[User]:
        """Возвращает пользователя по его имени пользователя."""
        result = await self.db.execute(select(User).where(User.username == username))
        return result.scalar_one_or_none()
    
    async def get_all(self) -> list[User]:
        """Возвращает всех пользователей."""
        result = await self.db.execute(select(User))
        return result.scalars().all()
    
    async def create(self, user_data: dict) -> User:
        """Создает нового пользователя."""
        new_user = User(**user_data)
        self.db.add(new_user)
        await self.db.commit()
        await self.db.refresh(new_user)
        return new_user
    
    async def update(self, user_id: int, user_data: dict) -> Optional[User]:
        """Обновляет данные пользователя."""
        user = await self.get_by_id(user_id)
        if not user:    
            return None
        for field, value in user_data.items():
            setattr(user, field, value)
        await self.db.commit()
        await self.db.refresh(user)
        return user