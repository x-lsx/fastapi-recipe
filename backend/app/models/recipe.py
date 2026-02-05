from sqlalchemy import Integer, String, Boolean, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import TYPE_CHECKING

from ..core.database import Base

if TYPE_CHECKING:
    from .user import User
    from .recipe_ingredient import RecipeIngredient
    from .step import RecipeStep

class RecipeCategory(Base):
    """Категория рецепта."""
    __tablename__ = 'recipe_categories'
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    slug: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    
    recipes: Mapped[list["Recipe"]] = relationship(back_populates="category")

class Recipe(Base):
    """Рецепт блюда."""
    __tablename__ = 'recipes'
    
    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    slug: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String(500), nullable=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("recipe_categories.id"), nullable=False)
    is_vegetarian: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    author: Mapped["User"] = relationship(back_populates="recipes")
    category: Mapped["RecipeCategory"] = relationship(back_populates="recipes")
    recipe_ingredients: Mapped[list["RecipeIngredient"]] = relationship(back_populates="recipe", lazy="selectin")
    steps: Mapped[list["RecipeStep"]] = relationship(back_populates="recipe", order_by="RecipeStep.step_number", lazy="selectin")