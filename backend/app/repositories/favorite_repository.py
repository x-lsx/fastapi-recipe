from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from sqlalchemy import select

from ..models.favourites import FavouriteRecipe


class FavoriteRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    
    async def get_by_id(self, favorite_id: int) -> Optional[FavouriteRecipe]:
        """Возвращает избранный рецепт по его ID."""
        result = await self.db.execute(select(FavouriteRecipe).where(FavouriteRecipe.id == favorite_id))
        return result.scalar_one_or_none()
    
    async def get_by_user_id_and_recipe_id(self, user_id: int, recipe_id: int) -> Optional[FavouriteRecipe]:
        """Возвращает избранный рецепт по ID пользователя и ID рецепта."""
        result = await self.db.execute(
            select(FavouriteRecipe).where(
                FavouriteRecipe.user_id == user_id,
                FavouriteRecipe.recipe_id == recipe_id
            )
        )
        return result.scalar_one_or_none()
    
    async def get_all_by_user_id(self, user_id: int) -> list[FavouriteRecipe]:
        """Возвращает все избранные рецепты для конкретного пользователя."""
        result = await self.db.execute(select(FavouriteRecipe).where(FavouriteRecipe.user_id == user_id).options(selectinload(FavouriteRecipe.recipe)))
        return result.scalars().all()
    
    async def create(self, favorite_data: dict) -> FavouriteRecipe:
        """Создает новый избранный рецепт."""
        new_favorite = FavouriteRecipe(**favorite_data)
        self.db.add(new_favorite)
        await self.db.commit()
        await self.db.refresh(new_favorite)
        return new_favorite
    
    async def delete(self, favorite_id: int) -> bool:
        """Удаляет избранный рецепт по его ID."""
        favorite = await self.get_by_id(favorite_id)
        if not favorite:
            return False
        await self.db.delete(favorite)
        await self.db.commit()
        return True