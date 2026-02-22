from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

from .recipe import RecipeCardResponse

class FavouriteRecipeBase(BaseModel):
    user_id: int = Field(..., description="ID пользователя, который добавил рецепт в избранное")
    recipe_id: int = Field(..., description="ID рецепта, который был добавлен в избранное")
    
class FavouriteRecipeCreate(BaseModel):
    recipe_id: int = Field(..., description="ID рецепта, который был добавлен в избранное")

class FavoriteRecipeUpdate(FavouriteRecipeBase):
    user_id: Optional[int] = Field(None, description="ID пользователя, который добавил рецепт в избранное")
    recipe_id: Optional[int] = Field(None, description="ID рецепта, который был добавлен в избранное")
    
class FavouriteRecipeResponse(BaseModel):
    id: int
    user_id: int
    recipe: Optional[RecipeCardResponse] = None
    model_config = ConfigDict(from_attributes=True)
    
class FavoriteCreateResponse(BaseModel):
    id: int
    user_id: int
    recipe_id: int
    model_config = ConfigDict(from_attributes=True)