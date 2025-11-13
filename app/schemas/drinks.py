from __future__ import annotations
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, computed_field, field_validator


_ALLOWED_UNITS = {"mL", "tbsp", "tsp"}

_ALLOWED_TYPES = {
    "coffee", "espresso", "latte", "cappuccino", "macchiato", "americano", "mocha",
    "café au lait", "cafe au lait", "cortado", "affogato", "flat white", "mocha latte",
    "red eye", "black eye", "long black", "doppio", "breve", "vienna",
    "iced coffee", "iced latte", "cold brew", "nitro cold brew", "frappé", "frappe",
    "herbal tea", "black tea", "white tea", "rooibos tea", "matcha tea",
    "oolong tea", "chai tea", "green tea", "soda",
}

def _two_decimals(value: float) -> float:
    d = Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return float(d)


class IngredientEntry(BaseModel):
    id: int
    amount: float
    unit: str

    model_config = ConfigDict(from_attributes=True)

    @field_validator("amount")
    @classmethod
    def _amount_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("amount must be greater than 0")
        return v

    @field_validator("unit")
    @classmethod
    def _unit_allowed(cls, v: str) -> str:
        if v not in _ALLOWED_UNITS:
            raise ValueError(f"unit must be one of {sorted(_ALLOWED_UNITS)}")
        return v



class DrinkBase(BaseModel):
    name: str
    active: bool 
    description: str
    ingredients: Optional[List[IngredientEntry]] = None
    type: str
    production_cost: float
    mark_up_percentage: float



    @field_validator("name")
    @classmethod
    def _validate_name(cls, v: str) -> str:
        if not (1 <= len(v) <= 100):
            raise ValueError("name must be 1-100 characters")


        import re
        if not re.fullmatch(r"[A-Za-z0-9' ]{1,100}", v):
            raise ValueError("name may only contain letters, numbers, spaces, and apostrophes")
        return v

    @field_validator("description")
    @classmethod
    def _validate_description(cls, v: str) -> str:
        if not v or len(v) > 200:
            raise ValueError("description must be 1-200 characters")
        return v

    @field_validator("type")
    @classmethod
    def _validate_type(cls, v: str) -> str:
        if v.lower() not in _ALLOWED_TYPES:
            raise ValueError("type is not allowed for drinks")
        return v

    @field_validator("production_cost")
    @classmethod
    def _validate_production_cost(cls, v: float) -> float:
        if v < 0:
            raise ValueError("production_cost must be >= 0")
        return _two_decimals(v)

    @field_validator("mark_up_percentage")
    @classmethod
    def _validate_markup(cls, v: float) -> float:
        if v < 0:
            raise ValueError("mark_up_percentage must be >= 0")
        if float(v) != float(int(v)):
            raise ValueError("mark_up_percentage must be a whole number")
        return float(int(v))


class DrinkCreate(DrinkBase):
    active: bool | None = None



class DrinkRead(DrinkBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def sale_price(self) -> float:
        price = self.production_cost * (1.0 + (self.mark_up_percentage / 100.0))
        return _two_decimals(price)
