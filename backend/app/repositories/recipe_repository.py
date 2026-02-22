from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.recipe import Recipe
from ..models.recipe import Category
from ..models.step import RecipeStep
from ..models.recipe_ingredient import RecipeIngredient

class RecipeRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, recipe_id: int) -> Optional[Recipe]:
        """Возвращает рецепт по его ID (без связей)."""
        result = await self.db.execute(select(Recipe).where(Recipe.id == recipe_id))
        return result.scalar_one_or_none()



    async def get_by_id_full(self, recipe_id: int) -> Optional[Recipe]:
        """Возвращает полный рецепт по ID со всеми связями."""
        query = select(Recipe).where(Recipe.id == recipe_id).options(
            selectinload(Recipe.author),
            selectinload(Recipe.categories),
            selectinload(Recipe.recipe_ingredients).selectinload(
                RecipeIngredient.product),
            selectinload(Recipe.recipe_ingredients).selectinload(
                RecipeIngredient.unit),
            selectinload(Recipe.steps)
        )
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_by_title(self, title: str) -> Optional[Recipe]:
        """Возвращает рецепт по его названию (без связей)."""
        result = await self.db.execute(select(Recipe).where(Recipe.title == title))
        return result.scalar_one_or_none()

    async def get_by_slug(self, slug: str) -> Optional[Recipe]:
        """Возвращает рецепт по его слагу (без связей)."""
        result = await self.db.execute(select(Recipe).where(Recipe.slug == slug))
        return result.scalar_one_or_none()

    async def get_by_slug_full(self, slug: str) -> Optional[Recipe]:
        """Возвращает полный рецепт по слагу со всеми связями."""
        query = select(Recipe).where(Recipe.slug == slug).options(
            selectinload(Recipe.author),
            selectinload(Recipe.categories),
            selectinload(Recipe.recipe_ingredients).selectinload(
                RecipeIngredient.product),
            selectinload(Recipe.recipe_ingredients).selectinload(
                RecipeIngredient.unit),
            selectinload(Recipe.steps)
        )
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Recipe]:
        """Возвращает все рецепты (только базовые данные для карточек)."""
        result = await self.db.execute(select(Recipe))
        return result.scalars().all()

    async def get_all_full(self) -> list[Recipe]:
        """Возвращает все рецепты со всеми связями."""
        query = select(Recipe).options(
            selectinload(Recipe.author),
            selectinload(Recipe.categories),
            selectinload(Recipe.recipe_ingredients).selectinload(
                RecipeIngredient.product),
            selectinload(Recipe.recipe_ingredients).selectinload(
                RecipeIngredient.unit),
            selectinload(Recipe.steps)
        )
        result = await self.db.execute(query)
        return result.scalars().all()

    async def create(self, recipe_data: dict) -> Recipe:
        """Создает новый рецепт."""
        new_recipe = Recipe(**recipe_data)
        self.db.add(new_recipe)
        await self.db.commit()
        await self.db.refresh(new_recipe)
        return new_recipe

    async def update(self, recipe_id: int, recipe_data: dict) -> Optional[Recipe]:
        """Обновляет данные рецепта."""
        recipe = await self.get_by_id(recipe_id)
        if not recipe:
            return None
        for field, value in recipe_data.items():
            setattr(recipe, field, value)
        await self.db.commit()
        await self.db.refresh(recipe)
        return recipe

    async def delete(self, recipe_id: int) -> bool:
        """Удаляет рецепт по его ID."""
        recipe = await self.get_by_id(recipe_id)
        if not recipe:
            return False
        await self.db.delete(recipe)
        await self.db.commit()
        return True

    async def get_cards(
        self,
        category_slug: Optional[str],
        search_query: Optional[str],
        limit: int,
        offset: int
    ) -> list[Recipe]:
        """Возвращает рецепты-карточки с пагинацией и фильтрацией по категории."""
        query = (
            select(Recipe)
            .options(
                selectinload(Recipe.categories)           
            )
            .order_by(Recipe.created_at.desc())           
            )

        if category_slug:
            query = query.where(
                Recipe.categories.any(Category.slug == category_slug)
            )

        if search_query:
            query = query.where(
                Recipe.title.ilike(f"%{search_query}%")
            )

        query = query.limit(limit).offset(offset)

        result = await self.db.execute(query)
        return result.scalars().all()