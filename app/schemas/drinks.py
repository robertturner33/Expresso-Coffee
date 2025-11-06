from __future__ import annotations
from typing import Optional, List
from pydantic import BaseModel, ConfigDict
from datetime import datetime


class IngredientEntry(BaseModel):
    id: int
    amount: float
    unit: str

    model_config = ConfigDict(from_attributes=True)


class DrinkBase(BaseModel):
    name: str
    active: bool = True
    description: Optional[str] = None
    ingredients: Optional[List[IngredientEntry]] = None
    type: str
    production_cost: float
    mark_up_percentage: float


class DrinkCreate(DrinkBase):
    pass


class DrinkRead(BaseModel):
    id: int
    name: str
    active: bool = True
    description: Optional[str] = None
    ingredients: Optional[list[IngredientEntry]] = None
    type: str
    production_cost: float
    mark_up_percentage: float
    sale_price: float
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)