from pydantic import BaseModel, ConfigDict
from typing import Optional


class CustomerCreate(BaseModel):
    active: bool
    firstname: str
    lastname: str
    email: str
    lifetime_spent: Optional[float] = 0.00


class CustomerRead(BaseModel):
    id: int
    firstname: str
    lastname: str
    email: str
    lifetime_spent: float

    model_config = ConfigDict(from_attributes=True)
