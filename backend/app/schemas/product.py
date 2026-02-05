from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime

class ProductBase(BaseModel):
    name: str = Field(..., max_length=100, description="Название продукта")
    image_url: Optional[str] = Field(None, description="URL изображения продукта")
    
class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    name: Optional[str] = Field(None, max_length=100, description="Название продукта")
    image_url: Optional[str] = Field(None, description="URL изображения продукта")

class ProductResponse(ProductBase):
    id: int
    slug: str = Field(..., max_length=100, description="Уникальный слаг продукта")
    model_config = ConfigDict(from_attributes=True)


class UnitBase(BaseModel):
    name: str = Field(..., max_length=50, description="Название единицы измерения")
    
class UnitCreate(UnitBase):
    pass

class UnitUpdate(UnitBase):
    name: Optional[str] = Field(None, max_length=50, description="Название единицы измерения")


class UnitResponse(UnitBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
    