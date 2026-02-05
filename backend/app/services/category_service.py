from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List
from slugify import slugify


from ..schemas.recipe import CategoryResponse, CategoryCreate, CategoryUpdate
from ..repositories.recipe_category_repository import RecipeCategoryRepository


class RecipeCategoryService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.category_repository = RecipeCategoryRepository(db)

    async def _generate_slug(self, name: str) -> str:
        base_slug = slugify(name)
        slug = base_slug
        index = 1
        while await self.category_repository.get_by_slug(slug):
            slug = f"{base_slug}-{index}"
            index += 1
        return slug
    
    async def get_category_by_id(self, category_id: int) -> Optional[CategoryResponse]:
        category = await self.category_repository.get_by_id(category_id)
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена"
            )
        return CategoryResponse.model_validate(category)

    async def get_category_by_name(self, category_name: str) -> Optional[CategoryResponse]:
        category = await self.category_repository.get_by_name(category_name)
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена"
            )
        return CategoryResponse.model_validate(category)

    async def get_category_by_slug(self, slug: str) -> Optional[CategoryResponse]:
        category = await self.category_repository.get_by_name(slug)
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена."
            )
        return CategoryResponse.model_validate(category)

    async def get_all_category(self) -> List[CategoryResponse]:
        categories = await self.category_repository.get_all()
        return [CategoryResponse.model_validate(category) for category in categories]

    async def create_category(self, category_data: CategoryCreate) -> CategoryResponse:
        category_exists = await self.category_repository.get_by_name(category_data.name)
        if category_exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Категория с таким названием уже существует."
            )
        category_dict = category_data.model_dump()
        category_dict["slug"] = await self._generate_slug(category_data.name)
        new_category = await self.category_repository.create(category_dict)
        return CategoryResponse.model_validate(new_category)

    async def update_category(self, category_id: int, category_data: CategoryUpdate) -> CategoryResponse:
        updated_data = category_data.model_dump(exclude_unset=True)
        updated_category = await self.category_repository.update(category_id, updated_data)
        if not updated_category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена."
            )
        return CategoryResponse.model_validate(updated_category)
    
    async def delete_category(self, category_id: int) -> None:
        success = await self.category_repository.delete(category_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена."
            )