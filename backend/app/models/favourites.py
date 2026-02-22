from sqlalchemy import Integer, String, ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import  Optional
from ..core.database import Base


class FavouriteRecipe(Base):
    __tablename__ = "favourite_recipes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    recipe_id: Mapped[int] = mapped_column(Integer, ForeignKey("recipes.id"), nullable=False)
    
    user: Mapped["User"] = relationship("User", back_populates="favourite_recipes")
    recipe: Mapped["Recipe"] = relationship("Recipe", back_populates="favourited_by")