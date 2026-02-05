from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models.recipe_ingredient import RecipeIngredient

class RecipeIngredientsRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_by_id(self, ingredient_id: int) -> Optional[RecipeIngredient]:
        """Возвращает ингредиент рецепта по его ID."""
        result = await self.db.execute(select(RecipeIngredient).where(RecipeIngredient.id == ingredient_id))
        return result.scalar_one_or_none()
    
    async def get_by_recipe_id(self, recipe_id: int) -> list[RecipeIngredient]:
        """Возвращает все ингредиенты рецепта по ID рецепта."""
        result = await self.db.execute(select(RecipeIngredient).where(RecipeIngredient.recipe_id == recipe_id))
        return result.scalars().all()
    
    async def create(self, ingredient_data: dict) -> RecipeIngredient:
        """Создает новый ингредиент рецепта."""
        new_ingredient = RecipeIngredient(**ingredient_data)
        self.db.add(new_ingredient)
        await self.db.commit()
        await self.db.refresh(new_ingredient)
        return new_ingredient
    
    async def update(self, ingredient_id: int, ingredient_data: dict) -> Optional[RecipeIngredient]:
        """Обновляет данные ингредиента рецепта."""
        ingredient = await self.get_by_id(ingredient_id)
        if not ingredient:    
            return None
        for field, value in ingredient_data.items():
            setattr(ingredient, field, value)
        await self.db.commit()
        await self.db.refresh(ingredient)
        return ingredient
    
    async def delete(self, ingredient_id: int) -> bool:
        """Удаляет ингредиент рецепта по его ID."""
        ingredient = await self.get_by_id(ingredient_id)
        if not ingredient:
            return False
        await self.db.delete(ingredient)
        await self.db.commit()
        return True