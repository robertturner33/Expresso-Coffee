from __future__ import annotations
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import List, Optional, Annotated
from pydantic import BaseModel, ConfigDict, Field, computed_field, field_validator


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
    amount: Annotated[float, Field(gt=0)]
    unit: Annotated[str, Field(description="Measurement unit: tsp, tbsp, or mL")]

    model_config = ConfigDict(from_attributes=True)

    @field_validator("unit", mode="after")
    @classmethod
    def _unit_allowed(cls, v: str) -> str:
        if v not in _ALLOWED_UNITS:
            raise ValueError(f"unit must be one of {sorted(_ALLOWED_UNITS)}")
        return v



class DrinkBase(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=100, pattern=r"^[A-Za-z0-9' ]{1,100}$")]
    active: bool
    description: Annotated[str, Field(min_length=1, max_length=200)]
    ingredients: Optional[List[IngredientEntry]] = None
    type: Annotated[str, Field(description="Allowed drink type")]
    production_cost: Annotated[float, Field(ge=0)]
    mark_up_percentage: Annotated[float, Field(ge=0)]



    @field_validator("name", mode="before")
    @classmethod
    def _name_strip(cls, v: str) -> str:
        return v.strip() if isinstance(v, str) else v

    @field_validator("description", mode="before")
    @classmethod
    def _description_strip(cls, v: str) -> str:
        return v.strip() if isinstance(v, str) else v

    @field_validator("type", mode="before")
    @classmethod
    def _normalize_type(cls, v: str) -> str:
        return v.strip().lower() if isinstance(v, str) else v

    @field_validator("type", mode="after")
    @classmethod
    def _validate_type(cls, v: str) -> str:
        allowed = {t.lower() for t in _ALLOWED_TYPES}
        if v not in allowed:
            raise ValueError("type is not allowed for drinks")
        return v

    @field_validator("production_cost", mode="after")
    @classmethod
    def _round_production_cost(cls, v: float) -> float:
        return _two_decimals(v)

    @field_validator("mark_up_percentage", mode="after")
    @classmethod
    def _validate_markup(cls, v: float) -> float:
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


class DrinkUpdateIngredients(BaseModel):
    """Schema for updating the ingredients list of a drink."""
    ingredients: List[IngredientEntry]

    model_config = ConfigDict(from_attributes=True)
