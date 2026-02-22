from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional, List
from datetime import datetime

from .user import UserResponse
from .step import StepResponse
from .recipe_ingredients import RecipeIngredientResponse
from .pagination import PaginationParams


class Category(BaseModel):
    name: str = Field(..., max_length=100, description="Название категории рецепта")
    slug: str = Field(..., max_length=100, description="Уникальный слаг категории рецепта")
    
class CategoryCreate(Category):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100, description="Название категории рецепта")
    slug: Optional[str] = Field(None, max_length=100, description="Уникальный слаг категории рецепта")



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
    image_url: Optional[str] = None
    is_vegetarian: bool = False
    
    ingredients: List[RecipeIngredientCreate] = Field(..., min_items=1)  
    steps: List[RecipeStepCreate] = Field(..., min_items=1)  
    categories: List[int] = Field(..., description="Список ID категорий рецепта")


    
class RecipeCardResponse(BaseModel):
    id: int
    title: str
    slug: str
    is_vegetarian: bool
    author_id: int
    image_url: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)
    
class CategoryResponse(Category):
    id: int
    model_config = ConfigDict(from_attributes=True)


class RecipeDetailResponse(BaseModel):
    id: int
    title: str
    slug: str
    description: Optional[str]
    image_url: Optional[str] = None
    is_vegetarian: bool
    created_at: datetime
    author: UserResponse
    
    categories: List[CategoryResponse] = []
    ingredients: List[RecipeIngredientResponse] = Field(alias="recipe_ingredients")
    steps: List[StepResponse]
    
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class RecipeResponse(RecipeDetailResponse):
    """Полный ответ рецепта (для обратной совместимости)."""
    pass 


class RecipeListResponse(BaseModel):
    recipes: List[RecipeCardResponse]
    meta: PaginationParams
    
    model_config = ConfigDict(from_attributes=True)