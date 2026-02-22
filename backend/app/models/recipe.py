from sqlalchemy import Integer, String, Boolean, DateTime, ForeignKey, func, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import TYPE_CHECKING, Optional, List

from ..core.database import Base


class Category(Base):
    """Категория рецепта."""
    __tablename__ = 'categories'
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    slug: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    
    recipes: Mapped[List["Recipe"]] = relationship("Recipe", secondary="recipe_categories", back_populates="categories")

class Recipe(Base):
    """Рецепт блюда."""
    __tablename__ = 'recipes'
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String(500), nullable=True)
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    is_vegetarian: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    author: Mapped["User"] = relationship(back_populates="recipes")
    recipe_ingredients: Mapped[list["RecipeIngredient"]] = relationship(back_populates="recipe", lazy="selectin")
    steps: Mapped[list["RecipeStep"]] = relationship(back_populates="recipe", order_by="RecipeStep.step_number", lazy="selectin")
    categories: Mapped[List["Category"]] = relationship("Category", secondary="recipe_categories", back_populates="recipes")
    favourited_by: Mapped[List["FavouriteRecipe"]] = relationship(back_populates="recipe")

recipe_categories = Table(
    "recipe_categories",
    Base.metadata,
    Column("recipe_id", Integer, ForeignKey("recipes.id"), primary_key=True),
    Column("category_id", Integer, ForeignKey("categories.id"), primary_key=True),
)