from pydantic import BaseModel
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

    class Config:
        orm_mode = True
