from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
from datetime import datetime

class StepBase(BaseModel):
    recipe_id: int = Field(..., description="ID рецепта")
    step_number: int = Field(..., description="Номер шага в рецепте")
    instruction: str = Field(..., max_length=1000, description="Инструкция для шага рецепта")
    image_url: Optional[str] = Field(None, description="URL изображения для шага рецепта")

class StepCreate(StepBase):
    pass

class StepUpdate(BaseModel):
    step_number: Optional[int] = Field(None, description="Номер шага в рецепте")
    instruction: Optional[str] = Field(None, max_length=1000, description="Инструкция для шага рецепта")
    image_url: Optional[str] = Field(None, description="URL изображения для шага рецепта")

class StepResponse(StepBase):
    id: int

    model_config = ConfigDict(from_attributes=True)