from pydantic import BaseModel, ConfigDict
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

    # Pydantic V2 fix: use model_config with ConfigDict and from_attributes
    model_config = ConfigDict(
        from_attributes=True
    )
