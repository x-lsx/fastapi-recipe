from sqlalchemy import Integer, String, ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from ..core.database import Base

if TYPE_CHECKING:
    from .recipe import Recipe
    from .ingredient import Product, Unit

class RecipeIngredient(Base):
    """Ингредиент рецепта."""
    __tablename__ = "recipe_ingredients"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    
    recipe_id: Mapped[int] = mapped_column(ForeignKey("recipes.id", ondelete="CASCADE"), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id", ondelete="CASCADE"), nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    unit_id: Mapped[int] = mapped_column(ForeignKey("units.id", ondelete="SET NULL"), nullable=True)
    
    recipe: Mapped["Recipe"] = relationship(back_populates="recipe_ingredients")
    product: Mapped["Product"] = relationship(back_populates="ingredients")
    unit: Mapped[Optional["Unit"]] = relationship(back_populates="ingredients")
    
    