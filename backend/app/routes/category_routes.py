from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.database import get_db
from ..utils.dependencies import get_current_active_superuser
from ..services.category_service import RecipeCategoryService
from ..schemas.recipe import CategoryCreate, CategoryResponse
from ..models.user import User

router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("/", response_model=list[CategoryResponse], status_code=status.HTTP_200_OK)
async def get_categories(
    db: AsyncSession = Depends(get_db),
):
    category_service = RecipeCategoryService(db)
    return await category_service.get_all_category()


@router.post("/new", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(
    category_data: CategoryCreate,
    current_user: User = Depends(get_current_active_superuser),
    db: AsyncSession = Depends(get_db),
):
    category_service = RecipeCategoryService(db)
    return await category_service.create_category(category_data=category_data)

