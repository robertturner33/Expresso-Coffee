from pydantic import BaseModel, ConfigDict
from typing import Optional

class DrinkBase(BaseModel):
    name: str
    active: bool = True
    price: float
    size: str
    ingredients: Optional[str] = None

class DrinkCreate(DrinkBase):
    pass

class DrinkRead(DrinkBase):
    id: int

    # Pydantic V2 fix: use model_config with ConfigDict and from_attributes
    model_config = ConfigDict(
        from_attributes=True
    )
