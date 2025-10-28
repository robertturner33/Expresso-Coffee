from pydantic import BaseModel, Field
from datetime import date


class GCCreate(BaseModel):
    code: str
    purchase_date: date
    initial_balance: float = Field(gt=0)
    remaining_balance: float = Field(gt=0)
    active: bool


class GCbase(GCCreate):
    id: int
    code: str
    purchase_date: date
    initial_balance: float = Field(gt=0)
    remaining_balance: float = Field(gt=0)
    active: bool
