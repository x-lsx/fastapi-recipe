from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List

from ..schemas.product import UnitCreate, UnitUpdate, UnitResponse
from ..repositories.unit_repository import UnitRepository

UNIT_NOT_FOUND = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Единица измерения не найдена."
    )


class UnitService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.unit_repository = UnitRepository(db)

    async def get_unit_by_id(self, unit_id: int) -> UnitResponse:
        unit = await self.unit_repository.get_by_id(unit_id)
        if not unit:
            raise UNIT_NOT_FOUND
        return UnitResponse.model_validate(unit)
    
    async def get_unit_by_name(self, name: str) -> UnitResponse:
        unit = await self.unit_repository.get_by_name(name)
        if not unit:
            raise UNIT_NOT_FOUND
        return UnitResponse.model_validate(unit)
    
    async def get_all_units(self) -> List[UnitResponse]:
        units = await self.unit_repository.get_all()
        return [UnitResponse.model_validate(unit) for unit in units]
    
    async def create_unit(self, unit_data: UnitCreate) -> UnitResponse:
        unit_exists = await self.unit_repository.get_by_name(unit_data.name)
        if unit_exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Единица измерения с таким именем уже существует."
            )
        unit_dict = unit_data.model_dump()
        new_unit = await self.unit_repository.create(unit_dict)
        return UnitResponse.model_validate(new_unit)
    
    async def update_unit(self, unit_id: int, unit_data: UnitUpdate) -> UnitResponse:
        unit = await self.unit_repository.get_by_id(unit_id)
        if not unit:
            raise UNIT_NOT_FOUND
        updated_data = unit_data.model_dump(exclude_unset=True)
        updated_unit = await self.unit_repository.update(unit_id, updated_data)
        return UnitResponse.model_validate(updated_unit)
    
    async def delete_unit(self, unit_id: int) -> None:
        unit = await self.unit_repository.get_by_id(unit_id)
        if not unit:
            raise UNIT_NOT_FOUND
        await self.unit_repository.delete(unit_id)