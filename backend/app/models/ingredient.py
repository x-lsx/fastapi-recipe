from sqlalchemy import Integer, String, ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import  Optional
from ..core.database import Base


class Product(Base):
    """Продукт."""
    __tablename__ = "products"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    slug: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    image_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    ingredients: Mapped[list["RecipeIngredient"]] = relationship(back_populates="product")
    
    
class Unit(Base):
    """Единица измерения."""
    __tablename__ = "units"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    
    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    
    ingredients: Mapped[list["RecipeIngredient"]] = relationship(back_populates="unit")

