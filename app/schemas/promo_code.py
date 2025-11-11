from pydantic import BaseModel, Field, field_validator, ValidationInfo
from datetime import date
import re


class PromoCreate(BaseModel):
    name: str
    description: str
    type: str
    amount: float = Field(gt=0)
    start_date: date
    end_date: date


class PromoCodeRead(PromoCreate):
    model_config = {"from_attributes": True}
    id: int
