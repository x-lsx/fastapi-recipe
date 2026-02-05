from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime

from .product import ProductResponse, UnitResponse


class RecipeIngredientBase(BaseModel):
    recipe_id: int = Field(..., description="ID рецепта")
    product_id: int = Field(..., description="ID продукта")
    quantity: float = Field(..., description="Количество продукта")
    unit_id: Optional[int] = Field(None, description="ID единицы измерения")
    
class RecipeIngredientCreate(RecipeIngredientBase):
    pass

class RecipeIngredientUpdate(BaseModel):
    product_id: Optional[int] = Field(None, description="ID продукта")
    quantity: Optional[float] = Field(None, description="Количество продукта")
    unit_id: Optional[int] = Field(None, description="ID единицы измерения")
    
class RecipeIngredientResponse(BaseModel):
    id: int
    recipe_id: int = Field(..., description="ID рецепта")
    product: ProductResponse
    unit: Optional[UnitResponse] = Field(None, description="Единица измерения")
    quantity: float = Field(..., description="Количество продукта")

    model_config = ConfigDict(from_attributes=True)
    