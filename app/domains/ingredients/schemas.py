# app/domains/ingredients/schemas.py
from pydantic import BaseModel
from typing import Optional

class IngredientBase(BaseModel):
    name: str
    active: bool = True
    purchasing_cost: float
    unit_amount: float
    unit_of_measure: str
    allergens: Optional[str] = None

class IngredientCreate(IngredientBase):
    pass

class IngredientRead(IngredientBase):
    id: int

    class Config:
        orm_mode = True
