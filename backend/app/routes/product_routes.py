from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional 

from ..core.database import get_db
from ..services.product_service import ProductService
from ..schemas.product import ProductResponse, ProductCreate
from ..utils.dependencies import get_current_user, get_current_active_superuser
from ..models.user import User

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=list[ProductResponse], status_code=status.HTTP_200_OK)
async def get_products(
    search_name: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    product_service = ProductService(db)
    if not search_name:
        return await product_service.get_all_products()
    return await product_service.get_product_by_name(search_name=search_name)

@router.post("/new", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(
    product_data: ProductCreate,
    current_user: User = Depends(get_current_active_superuser),
    db: AsyncSession = Depends(get_db),
):
    product_service = ProductService(db)
    return await product_service.create_product(product_data=product_data)

