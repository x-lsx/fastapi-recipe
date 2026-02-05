from sqlalchemy import Integer, String, ForeignKey, Float, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from ..core.database import Base

if TYPE_CHECKING:
    from .recipe import Recipe

class RecipeStep(Base):
    """Шаг рецепта."""
    __tablename__ = "recipe_steps"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)

    recipe_id: Mapped[int] = mapped_column(ForeignKey("recipes.id", ondelete="CASCADE"), nullable=False)
    step_number: Mapped[int] = mapped_column(Integer, nullable=False)
    instruction: Mapped[str] = mapped_column(String(1000), nullable=False)
    image_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    
    recipe: Mapped["Recipe"] = relationship(back_populates="steps")

    __table_args__ = (
        UniqueConstraint('recipe_id', 'step_number', name='uix_recipe_step_number'),
    )