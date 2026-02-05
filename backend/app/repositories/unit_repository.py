from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models.ingredient import Unit


class UnitRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, unit_id: int) -> Optional[Unit]:
        """Возвращает единицу измерения по ее ID."""
        result = await self.db.execute(select(Unit).where(Unit.id == unit_id))
        return result.scalar_one_or_none()

    async def get_by_name(self, name: str) -> Optional[Unit]:
        """Возвращает единицу измерения по ее названию."""
        result = await self.db.execute(select(Unit).where(Unit.name == name))
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Unit]:
        """Возвращает все единицы измерения."""
        result = await self.db.execute(select(Unit))
        return result.scalars().all()
    
    async def create(self, unit_data: dict) -> Unit:
        """Создает новую единицу измерения."""
        new_unit = Unit(**unit_data)
        self.db.add(new_unit)
        await self.db.commit()
        await self.db.refresh(new_unit)
        return new_unit
    
    async def update(self, unit_id: int, unit_data: dict) -> Optional[Unit]:
        """Обновляет данные единицы измерения."""
        unit = await self.get_by_id(unit_id)
        if not unit:    
            return None
        for field, value in unit_data.items():
            setattr(unit, field, value)
        await self.db.commit()
        await self.db.refresh(unit)
        return unit
    
    async def delete(self, unit_id: int) -> bool:
        """Удаляет единицу измерения по ее ID."""
        unit = await self.get_by_id(unit_id)
        if not unit:
            return False
        await self.db.delete(unit)
        await self.db.commit()
        return True