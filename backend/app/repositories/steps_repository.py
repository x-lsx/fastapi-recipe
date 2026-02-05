from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models.step import RecipeStep


class RecipeStepRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def get_by_id(self, step_id: int) -> Optional[RecipeStep]:
        """Возвращает шаг по его ID."""
        result = await self.db.execute(select(RecipeStep).where(RecipeStep.id == step_id))
        return result.scalar_one_or_none()
    
    async def get_by_recipe_id(self, recipe_id: int) -> list[RecipeStep]:
        """Возвращает все шаги рецепта по ID рецепта."""
        result = await self.db.execute(select(RecipeStep).where(RecipeStep.recipe_id == recipe_id).order_by(RecipeStep.step_number))
        return result.scalars().all()
    
    async def create(self, step_data: dict) -> RecipeStep:
        """Создает новый шаг рецепта."""
        new_step = RecipeStep(**step_data)
        self.db.add(new_step)
        await self.db.commit()
        await self.db.refresh(new_step)
        return new_step
    
    async def update(self, step_id: int, step_data: dict) -> Optional[RecipeStep]:
        """Обновляет данные шага рецепта."""
        step = await self.get_by_id(step_id)
        if not step:    
            return None
        for field, value in step_data.items():
            setattr(step, field, value)
        await self.db.commit()
        await self.db.refresh(step)
        return step
    
    async def delete(self, step_id: int) -> bool:
        """Удаляет шаг рецепта по его ID."""
        step = await self.get_by_id(step_id)
        if not step:
            return False
        await self.db.delete(step)
        await self.db.commit()
        return True