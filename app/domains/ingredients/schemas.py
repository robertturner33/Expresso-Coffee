from app.domains.ingredients.schemas import IngredientBase, IngredientCreate, IngredientRead
from pydantic import BaseModel, Field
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

