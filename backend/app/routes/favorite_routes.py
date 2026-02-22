from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.database import get_db
from ..utils.dependencies import get_current_user

from ..models.user import User
from ..schemas.favorite import FavouriteRecipeResponse
from ..services.favorite_service import FavoriteService




router = APIRouter(prefix="/favorites", tags=["favorites"])

@router.get("/", response_model=list[FavouriteRecipeResponse], status_code=status.HTTP_200_OK)
async def get_favorite_recipes(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Получить избранные рецепты текущего пользователя."""
    favorite_service = FavoriteService(db)
    return await favorite_service.get_all_favorites_by_user_id(current_user.id)


@router.post("/{recipe_id}", status_code=status.HTTP_201_CREATED)
async def add_favorite_recipe(
    recipe_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Добавить рецепт в избранное текущего пользователя."""
    favorite_service = FavoriteService(db)
    return await favorite_service.add_favorite(user_id=current_user.id, recipe_id=recipe_id)


@router.delete("/{favorite_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_favorite_recipe(
    favorite_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Удалить рецепт из избранного текущего пользователя."""
    favorite_service = FavoriteService(db)
    await favorite_service.remove_favorite(user_id=current_user.id, favorite_id=favorite_id)