from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List

from ..schemas.recipe_ingredients import RecipeIngredientResponse, RecipeIngredientCreate, RecipeIngredientUpdate
from ..repositories.recipe_ingredients_repository import RecipeIngredientsRepository


class RecipeIngredientsService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.ingredient_repository = RecipeIngredientsRepository(db)
        
    async def get_ingredient_by_id(self, ingredient_id: int) -> RecipeIngredientResponse:
        """Возвращает ингредиент рецепта по его ID."""
        ingredient = await self.ingredient_repository.get_by_id(ingredient_id)
        if not ingredient:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Ингредиент рецепта не найден."
            )
        return RecipeIngredientResponse.model_validate(ingredient)
    
    async def get_ingredients_by_recipe_id(self, recipe_id: int) -> List[RecipeIngredientResponse]:
        """Возвращает все ингредиенты рецепта по ID рецепта."""
        ingredients = await self.ingredient_repository.get_by_recipe_id(recipe_id)
        if not ingredients:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Ингредиенты рецепта не найдены."
            )
        return [RecipeIngredientResponse.model_validate(ingredient) for ingredient in ingredients]
    
    async def create_ingredient(self, ingredient_data: RecipeIngredientCreate) -> RecipeIngredientResponse:
        """Создает новый ингредиент рецепта."""
        ingredient_dict = ingredient_data.model_dump()
        new_ingredient = await self.ingredient_repository.create(ingredient_dict)
        return RecipeIngredientResponse.model_validate(new_ingredient)