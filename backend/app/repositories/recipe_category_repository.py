from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from ..models.recipe import Category

class RecipeCategoryRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
        
        
    async def get_by_ids(self, ids: List[int]) -> List[Category]:
        if not ids:
            return []
        
        query = select(Category).where(Category.id.in_(ids))
        result = await self.db.execute(query)
        return result.scalars().all()
    async def get_by_id(self, category_id: int) -> Optional[Category]:
        """Возвращает категорию рецепта по ее ID."""
        result = await self.db.execute(select(Category).where(Category.id == category_id))
        return result.scalar_one_or_none()
    
    async def get_by_name(self, name: str) -> Optional[Category]:
        """Возвращает категорию рецепта по ее названию."""
        result = await self.db.execute(select(Category).where(Category.name == name))
        return result.scalar_one_or_none()
    
    async def get_by_slug(self, slug: str) -> Optional[Category]:
        """Возвращает категорию рецепта по ее слагу."""
        result = await self.db.execute(select(Category).where(Category.slug == slug))
        return result.scalar_one_or_none()
    
    async def get_all(self) -> list[Category]:
        """Возвращает все категории рецептов."""
        result = await self.db.execute(select(Category).options(selectinload(Category.recipes)))
        return result.scalars().all()
    
    async def create(self, category_data: dict) -> Category:
        """Создает новую категорию рецепта."""
        new_category = Category(**category_data)
        self.db.add(new_category)
        await self.db.commit()
        await self.db.refresh(new_category)
        return new_category
    
    async def update(self, category_id: int, category_data: dict) -> Optional[Category]:
        """Обновляет данные категории рецепта."""
        category = await self.get_by_id(category_id)
        if not category:    
            return None
        for field, value in category_data.items():
            setattr(category, field, value)
        await self.db.commit()
        await self.db.refresh(category)
        return category
    
    async def delete(self, category_id: int) -> bool:
        """Удаляет категорию рецепта по ее ID."""
        category = await self.get_by_id(category_id)
        if not category:
            return False
        await self.db.delete(category)
        await self.db.commit()
        return True