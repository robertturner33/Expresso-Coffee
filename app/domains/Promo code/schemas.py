from pydantic import BaseModel, Field, field_validator
from datetime import date


class Promo(BaseModel):
    name: str
    description:str
    type: str
    amount: float = Field(gt=0)
    start_date: date
    end_date: date

class PromoCreate(Promo):
    pass

class Promobase(Promo):
    id: int

