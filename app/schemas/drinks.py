from __future__ import annotations
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from typing import List, Optional, Annotated, Literal, Any
from pydantic import BaseModel, ConfigDict, Field, computed_field, field_validator, model_validator
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates
from ..enums import DrinkTypeEnum

def _two_decimals(value: float) -> float:
    d = Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return float(d)


class IngredientEntry(BaseModel):
    id: int
    amount: Annotated[float, Field(gt=0)]
    unit: Literal["mL", "tbsp", "tsp"]

    model_config = ConfigDict(from_attributes=True)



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
        allowed = {drink_type.value.lower() for drink_type in DrinkTypeEnum}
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
    pass


class DrinkRead(DrinkBase, ModelReadSchemaWithIDDates):
    
    @model_validator(mode='before')
    @classmethod
    def _extract_ingredients(cls, data: Any) -> Any:
        """Convert ingredient_list associations to IngredientEntry format."""
        if hasattr(data, 'ingredient_list'):
            # ORM object - extract from relationship
            ingredients = []
            for assoc in data.ingredient_list:
                ingredients.append({
                    'id': assoc.ingredient_id,
                    'amount': float(assoc.quantity),
                    'unit': assoc.unit
                })
            data.ingredients = ingredients
        return data

    @computed_field
    @property
    def sale_price(self) -> float:
        price = self.production_cost * (1.0 + (self.mark_up_percentage / 100.0))
        return _two_decimals(price)


class DrinkUpdateIngredients(BaseModel):
    """Schema for updating the ingredients list of a drink."""
    ingredients: List[IngredientEntry]

    model_config = ConfigDict(from_attributes=True)
