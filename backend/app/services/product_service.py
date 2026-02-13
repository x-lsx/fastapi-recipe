from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List
from slugify import slugify

from ..schemas.product import ProductCreate, ProductUpdate, ProductResponse
from ..repositories.product_repository import ProductRepository


class ProductService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.product_repository = ProductRepository(db)

    async def _generate_slug(self, name: str) -> str:
        base_slug = slugify(name)
        slug = base_slug
        index = 1
        while await self.product_repository.get_by_slug(slug):
            slug = f"{base_slug}-{index}"
            index += 1
        return slug

    async def get_product_by_id(self, product_id: int) -> ProductResponse:
        """Возвращает продукт по его ID."""
        product = await self.product_repository.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Продукт не найден")
        return ProductResponse.model_validate(product)

    async def get_product_by_name(self, search_name: Optional[str]) -> List[ProductResponse]:
        """Возвращает продукт по его названию."""
        product = await self.product_repository.get_products_by_search(search_name)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Продукт не найден")
        return [ProductResponse.model_validate(product) for product in product] if product else []
    
    async def get_product_by_slug(self, slug: str) -> ProductResponse:
        """Возвращает продукт по его слагу."""
        product = await self.product_repository.get_by_slug(slug)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Продукт не найден")
        return ProductResponse.model_validate(product)
    
    async def get_all_products(self) -> List[ProductResponse]:
        """Возвращает список всех продуктов."""
        products = await self.product_repository.get_all()
        return [ProductResponse.model_validate(product) for product in products]

    async def create_product(self, product_data: ProductCreate) -> ProductResponse:
        """Создает новый продукт."""
        product_exists = await self.product_repository.get_by_name(product_data.name)
        if product_exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Продукт с таким именем уже существует."
            )
        product_dict = product_data.model_dump()
        product_dict["slug"] = await self._generate_slug(product_data.name)
        new_product = await self.product_repository.create(product_dict)
        return ProductResponse.model_validate(new_product)
    
    async def update_product(self, product_id: int, product_data: ProductUpdate) -> ProductResponse:
        """Обновляет данные продукта."""
        updated_data = product_data.model_dump(exclude_unset=True)
        updated_product = await self.product_repository.update(product_id, updated_data)
        if not updated_product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Продукт не найден")
        return ProductResponse.model_validate(updated_product)
    
    async def delete_product(self, product_id: int) -> None:
        """Удаляет продукт по его ID."""
        success = await self.product_repository.delete(product_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Продукт не найден")
        