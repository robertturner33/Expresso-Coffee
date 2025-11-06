from typing import Optional, List
from pydantic import ConfigDict
from app.schemas.base import ModelCreateSchema, ModelReadSchemaWithID


class IngredientEntry(ModelCreateSchema):
    id: int
    amount: float
    unit: str

    model_config = ConfigDict(from_attributes=True)


class DrinkBase(ModelCreateSchema):
    name: str
    active: bool = True
    description: Optional[str] = None
    ingredients: Optional[List[IngredientEntry]] = None
    type: str
    production_cost: float
    mark_up_percentage: float


class DrinkCreate(DrinkBase):
    pass


class DrinkRead(ModelReadSchemaWithID):
    name: str
    active: bool = True
    description: Optional[str] = None
    ingredients: Optional[List[IngredientEntry]] = None
    type: str
    production_cost: float
    mark_up_percentage: float
    sale_price: float
    
    model_config = ConfigDict(from_attributes=True)
