from pydantic import BaseModel, ConfigDict
from typing import List, Optional

class DrinkIngredientBase(BaseModel):
    ingredient_id: int
    amount: float
    unit: str

class DrinkIngredientCreate(DrinkIngredientBase):
    pass

class DrinkIngredientRead(DrinkIngredientBase):
    drink_id: int

    model_config = ConfigDict(
        from_attributes=True
    )

class DrinkBase(BaseModel):
    name: str
    active: bool = True
    description: Optional[str] = None
    type: str  # coffee, tea, soda, etc.
    production_cost: float
    markup_percentage: float

class DrinkCreate(DrinkBase):
    ingredients: List[DrinkIngredientCreate]

class DrinkRead(DrinkBase):
    id: int
    ingredients: List[DrinkIngredientRead]
    sale_price: float

    model_config = ConfigDict(
        from_attributes=True
    )
