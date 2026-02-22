from sqlalchemy import Integer, String, Boolean, func, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from ..core.database import Base

class User(Base):
    """
    Пользователь системы.
    """
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key = True, autoincrement = True, index = True)
    username: Mapped[str] = mapped_column(String(20), nullable = False, unique = True)
    first_name: Mapped[str] = mapped_column(String(20), nullable = True)
    last_name: Mapped[str] = mapped_column(String(20), nullable = True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable = False)

    is_active: Mapped[bool] = mapped_column(Boolean, default = True)
    is_superuser: Mapped[bool] = mapped_column(Boolean, default = False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone = True), server_default = func.now())

    recipes: Mapped[list["Recipe"]] = relationship(back_populates="author")
    favourite_recipes: Mapped[list["FavouriteRecipe"]] = relationship(back_populates="user")
    
    def __repr__(self) -> str:
        return f"<User(id={self.id}, username={self.username})>"
