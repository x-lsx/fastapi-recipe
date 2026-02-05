from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional, List
from datetime import datetime

from .user import UserResponse
from .step import StepResponse
from .recipe_ingredients import RecipeIngredientResponse
from .pagination import PaginationParams


class Category(BaseModel):
    name: str = Field(..., max_length=100, description="Название категории рецепта")

    
class CategoryCreate(Category):
    pass

class CategoryUpdate(Category):
    name: Optional[str] = Field(None, max_length=100, description="Название категории рецепта")
    slug: Optional[str] = Field(None, max_length=100, description="Уникальный слаг категории рецепта")
    
class CategoryResponse(Category):
    id: int
    slug: str = Field(..., max_length=100, description="Уникальный слаг категории рецепта")
    
    model_config = ConfigDict(from_attributes=True)


class RecipeIngredientCreate(BaseModel):
    product_id: int
    quantity: float
    unit_id: Optional[int] = None

class RecipeStepCreate(BaseModel):
    step_number: int = Field(..., gt=0)  
    instruction: str
    image_url: Optional[str] = None

class RecipeCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=150)
    description: Optional[str] = None
    category_id: int
    is_vegetarian: bool = False
    
    ingredients: List[RecipeIngredientCreate] = Field(..., min_items=1)  
    steps: List[RecipeStepCreate] = Field(..., min_items=1)  


class RecipeCardResponse(BaseModel):
    """Краткая информация о рецепте для карточки."""
    id: int
    title: str
    slug: str
    is_vegetarian: bool
    category_id: int
    image_url: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)


class RecipeDetailResponse(BaseModel):
    """Полная информация о рецепте."""
    id: int
    title: str
    slug: str
    description: Optional[str]
    category_id: int
    is_vegetarian: bool
    created_at: datetime
    author_id: int
    
    ingredients: List[RecipeIngredientResponse] = Field(alias="recipe_ingredients")
    steps: List[StepResponse]
    
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class RecipeResponse(RecipeDetailResponse):
    """Полный ответ рецепта (для обратной совместимости)."""
    pass 


class RecipeListResponse(BaseModel):
    """Ответ с пагинированным списком рецептов."""
    recipes: List[RecipeCardResponse]
    meta: PaginationParams
    
    model_config = ConfigDict(from_attributes=True)