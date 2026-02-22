from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from ..core.database import get_db
from ..utils.dependencies import get_current_user
from ..services.recipe_service import RecipeService
from ..schemas.recipe import RecipeCardResponse, RecipeDetailResponse, RecipeResponse, RecipeCreate
from ..models.user import User

router = APIRouter(prefix="/recipes", tags=["recipes"])





@router.get("/{slug}", response_model=RecipeDetailResponse, status_code=status.HTTP_200_OK)
async def get_recipe_by_slug(slug: str, db: AsyncSession = Depends(get_db)):
    """Получить полную информацию о рецепте по слагу."""
    recipe_service = RecipeService(db)

    return await recipe_service.get_recipe_by_slug(slug)


@router.post("/new", response_model=RecipeResponse, status_code=status.HTTP_201_CREATED)
async def create_recipe(
    recipe_data: RecipeCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Создать новый рецепт."""
    recipe_service = RecipeService(db)
    return await recipe_service.create_recipe(author_id=current_user.id, recipe_data=recipe_data)


@router.get("/", response_model=list[RecipeCardResponse], status_code=status.HTTP_200_OK)
async def get_all_recipes(
        page: int = 1,
        size: int = 10,
        category: Optional[str] = None,
        search: Optional[str] = None,
        db: AsyncSession = Depends(get_db)):
    """Получить все рецепты (краткая информация для карточек)."""
    recipe_service = RecipeService(db)
    return await recipe_service.get_cards(category_slug=category, search_query=search, page=page, size=size)
