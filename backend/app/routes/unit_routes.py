from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from ..core.database import get_db
from ..services.unit_service import UnitService
from ..schemas.product import UnitResponse, UnitCreate, UnitUpdate
from ..utils.dependencies import get_current_active_superuser

router = APIRouter(prefix="/units", tags=["units"])

@router.get("/", response_model=list[UnitResponse], status_code=status.HTTP_200_OK)
async def get_all_units(
    db: AsyncSession = Depends(get_db),
):
    unit_service = UnitService(db)
    return await unit_service.get_all_units()

@router.post("/", response_model=UnitResponse, status_code=status.HTTP_201_CREATED)
async def create_unit(
    unit: UnitCreate,
    current_user = Depends(get_current_active_superuser),
    db: AsyncSession = Depends(get_db),
):
    unit_service = UnitService(db)
    return await unit_service.create_unit(unit)