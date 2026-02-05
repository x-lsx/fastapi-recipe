from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List
from slugify import slugify

from ..models.step import RecipeStep
from ..models.recipe import Recipe
from ..models.recipe_ingredient import RecipeIngredient
from ..schemas.recipe import RecipeResponse, RecipeCreate, RecipeCardResponse, RecipeDetailResponse
from ..repositories.recipe_repository import RecipeRepository


class RecipeService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.recipe_repository = RecipeRepository(db)

        self.RECIPE_NOT_FOUND = HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Рецепт не найден."
        )

    async def _generate_slug(self, title: str) -> str:
        base_slug = slugify(title)
        slug = base_slug
        index = 1
        while await self.recipe_repository.get_by_slug(slug):
            slug = f"{base_slug}-{index}"
            index += 1
        return slug

    async def get_recipe_by_id(self, recipe_id: int) -> RecipeDetailResponse:
        """Получить рецепт по ID с полной информацией."""
        recipe = await self.recipe_repository.get_by_id(recipe_id)
        if not recipe:
            raise self.RECIPE_NOT_FOUND
        return RecipeDetailResponse.model_validate(recipe)

    async def get_recipe_by_slug(self, slug: str) -> RecipeDetailResponse:
        """Получить рецепт по слагу с полной информацией."""
        recipe = await self.recipe_repository.get_by_slug_full(slug)
        if not recipe:
            raise self.RECIPE_NOT_FOUND
        return RecipeDetailResponse.model_validate(recipe)

    async def get_recipe_by_name(self, recipe_title: str) -> RecipeDetailResponse:
        """Получить рецепт по названию с полной информацией."""
        recipe = await self.recipe_repository.get_by_title(recipe_title)
        if not recipe:
            raise self.RECIPE_NOT_FOUND
        return RecipeDetailResponse.model_validate(recipe)

    async def get_all_recipe(self) -> List[RecipeCardResponse]:
        """Получить все рецепты (краткая информация для карточек)."""
        recipes = await self.recipe_repository.get_all()
        return [RecipeCardResponse.model_validate(recipe) for recipe in recipes]

    async def create_recipe(self, author_id: int, recipe_data: RecipeCreate) -> RecipeResponse:
        """Создать новый рецепт с ингредиентами и шагами."""
        slug = await self._generate_slug(recipe_data.title)
        
        recipe = Recipe(
            title=recipe_data.title,
            slug=slug,
            description=recipe_data.description,
            category_id=recipe_data.category_id,
            is_vegetarian=recipe_data.is_vegetarian,
            author_id=author_id,
        )
        self.db.add(recipe)
        await self.db.flush()
        
        # Добавляем ингредиенты
        if recipe_data.ingredients:
            for ingredient in recipe_data.ingredients:
                new_ingredient = RecipeIngredient(
                    recipe_id=recipe.id,
                    product_id=ingredient.product_id,
                    quantity=ingredient.quantity,
                    unit_id=ingredient.unit_id,
                )
                self.db.add(new_ingredient)
        
        # Добавляем шаги
        if recipe_data.steps:
            for step in recipe_data.steps:
                new_step = RecipeStep(
                    recipe_id=recipe.id,
                    step_number=step.step_number,
                    instruction=step.instruction,
                    image_url=step.image_url,
                )
                self.db.add(new_step)
            
        await self.db.commit()
        
        # Переезагружаем рецепт со всеми связями через selectinload
        recipe = await self.recipe_repository.get_by_id_full(recipe.id)
        return RecipeResponse.model_validate(recipe)
    
    async def get_cards(self, category_slug: Optional[str],
                        search_query: Optional[str], page: int, size: int) -> List[RecipeCardResponse]:
        """Получить рецепты-карточки с пагинацией и фильтрацией по категории."""
        if page < 1:
            page = 1
        if size < 1 or size > 20:
            size = 10
            
        offset = (page - 1) * size
        recipes = await self.recipe_repository.get_cards(category_slug, search_query, limit=size, offset=offset)
        return [RecipeCardResponse.model_validate(recipe) for recipe in recipes]