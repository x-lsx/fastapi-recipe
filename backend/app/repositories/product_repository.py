from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional


from ..models.ingredient import Product

class ProductRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def get_by_id(self, product_id: int) -> Optional[Product]:
        """Возвращает продукт по его ID."""
        result = await self.db.execute(select(Product).where(Product.id == product_id))
        return result.scalar_one_or_none()
    
    async def get_by_name(self, name: str) -> Optional[Product]:
        """Возвращает продукт по его названию."""
        result = await self.db.execute(select(Product).where(Product.name == name))
        return result.scalar_one_or_none()
    
    async def get_by_slug(self, slug: str) -> Optional[Product]:
        """Возвращает продукт по его слагу."""
        result = await self.db.execute(select(Product).where(Product.slug == slug))
        return result.scalar_one_or_none()
    
    async def get_products_by_search(self, search: Optional[str]) -> list[Product]:
        """Возвращает продукты по поисковому запросу."""
        query = select(Product)
        if search:
            query = query.where(Product.name.ilike(f"%{search}%"))
        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def get_all(self) -> list[Product]:
        """Возвращает все продукты."""
        result = await self.db.execute(select(Product))
        return result.scalars().all()
    
    async def create(self, product_data: dict) -> Product:
        """Создает новый продукт."""
        new_product = Product(**product_data)
        self.db.add(new_product)
        await self.db.commit()
        await self.db.refresh(new_product)
        return new_product
    
    async def update(self, product_id: int, product_data: dict) -> Optional[Product]:
        """Обновляет данные продукта."""
        product = await self.get_by_id(product_id)
        if not product:    
            return None
        for field, value in product_data.items():
            setattr(product, field, value)
        await self.db.commit()
        await self.db.refresh(product)
        return product

    async def delete(self, product_id: int) -> bool:
        """Удаляет продукт по его ID."""
        product = await self.get_by_id(product_id)
        if not product:
            return False
        await self.db.delete(product)
        await self.db.commit()
        return True

