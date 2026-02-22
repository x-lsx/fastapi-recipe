from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List
from slugify import slugify

from ..schemas.favorite import FavouriteRecipeCreate, FavouriteRecipeResponse, FavoriteCreateResponse
from ..repositories.favorite_repository import FavoriteRepository

class FavoriteService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.favorite_repository = FavoriteRepository(db)
        
    async def get_all_favorites_by_user_id(self, user_id: int) -> List[FavouriteRecipeResponse]:
        """Получить все избранные рецепты для конкретного пользователя."""
        favorites = await self.favorite_repository.get_all_by_user_id(user_id)
        return [FavouriteRecipeResponse.model_validate(favorite) for favorite in favorites]
    
    async def add_favorite(self, user_id: int, recipe_id: int) -> FavouriteRecipeResponse:
        """Добавить новый избранный рецепт для пользователя."""
        favorite_dict = {"recipe_id": recipe_id, "user_id": user_id}
        favorite_exists = await self.favorite_repository.get_by_user_id_and_recipe_id(user_id, recipe_id)
        if favorite_exists:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Рецепт уже добавлен в избранное.")
        
        new_favorite = await self.favorite_repository.create(favorite_dict)
        return FavoriteCreateResponse.model_validate(new_favorite)
    
    async def remove_favorite(self, user_id: int, favorite_id: int) -> None:
        """Удалить избранный рецепт по его ID для конкретного пользователя."""
        favorite_recipe = await self.favorite_repository.get_by_id(favorite_id)
        if not favorite_recipe or favorite_recipe.user_id != user_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Избранный рецепт не найден.")
        await self.favorite_repository.delete(favorite_id)
        
        return "Избранный рецепт удален."