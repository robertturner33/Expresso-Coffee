from pydantic import BaseModel, Field
from datetime import date


class PromoCreate(BaseModel):
    name: str
    description: str
    type: str
    amount: float = Field(gt=0)
    start_date: date
    end_date: date


class Promobase(PromoCreate):
    id: int
    name: str
    description: str
    type: str
    amount: float = Field(gt=0)
    start_date: date
    end_date: date
