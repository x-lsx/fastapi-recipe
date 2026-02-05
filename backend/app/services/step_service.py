from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import status, HTTPException
from typing import Optional, List


from ..schemas.step import StepResponse, StepCreate, StepUpdate
from ..repositories.steps_repository import RecipeStepRepository


class RecipeStepService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.step_repository = RecipeStepRepository(db)

    async def get_step_by_id(self, step_id: int) -> Optional[StepResponse]:
        step = await self.step_repository.get_by_id(step_id)
        if not step:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Шаг рецепта не найден."
            )
        return StepResponse.model_validate(step)

    async def get_all_steps(self) -> List[StepResponse]:
        steps = await self.step_repository.get_all()
        return [StepResponse.model_validate(step) for step in steps]

    async def create_step(self, step_data: StepCreate) -> StepResponse:
        step_dict = step_data.model_dump()
        new_step = await self.step_repository.create(step_dict)
        return StepResponse.model_validate(new_step)