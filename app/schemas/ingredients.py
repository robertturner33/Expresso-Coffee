from typing import Optional, Literal
from datetime import datetime
from decimal import Decimal
from pydantic import Field, field_validator
from app.schemas.base import ModelCreateSchema, ModelReadSchemaWithID
import re

VALID_UNITS = Literal["g", "lbs", "c", "oz", "fl oz", "L", "pt", "qt"]


class IngredientBase(ModelCreateSchema):
    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Maximum 100 alphanumeric characters, spaces, and apostrophes"
    )
    active: bool = Field(..., description="Required boolean flag")
    purchasing_cost: Decimal = Field(
        ...,
        gt=0,
        description="Price with two decimal precision"
    )
    unit_amount: Decimal = Field(
        ...,
        gt=0,
        description="Amount with two decimal precision"
    )
    unit_of_measure: VALID_UNITS = Field(
        ...,
        description="One of: g (gram), lbs (pounds), c (cup), oz (dry ounce), fl oz(fluid oz), L (liter), pt (pint), qt (quart)"
    )
    
    @field_validator('unit_of_measure')
    @classmethod
    def validate_unit(cls, v: str):
        allowed = {"g", "lbs", "c", "oz", "fl oz", "L", "pt", "qt"}
        if v not in allowed:
            raise ValueError("Input should be 'g', 'lbs', 'c', 'oz', 'fl oz', 'L', 'pt' or 'qt'")
        return v
    allergens: Optional[str] = Field(
        None,
        description="Comma-separated list of allergen words"
    )

    @field_validator('purchasing_cost', 'unit_amount')
    @classmethod
    def validate_two_decimal_places(cls, v: Decimal):
        try:
            exp_raw = int(v.as_tuple().exponent)
            exp = -exp_raw if exp_raw < 0 else 0
        except Exception:
            raise ValueError('ensure that there are no more than 2 decimal places')
        if exp > 2:
            raise ValueError('ensure that there are no more than 2 decimal places')
        return v

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str):
        if len(v) > 100:
            raise ValueError('String should have at most 100 characters')
        if not re.match(r"^[a-zA-Z0-9\s']+$", v):
            raise ValueError('string does not match pattern')
        return v

    @field_validator('allergens')
    @classmethod
    def validate_allergens(cls, v):
        if v is None:
            return v
        parts = [p.strip() for p in v.split(',')]
        if not all(p.replace(' ', '').isalpha() for p in parts if p):
            raise ValueError("Allergens must be words separated by commas")
        return v



class IngredientCreate(IngredientBase):
    """Schema for creating a new ingredient."""
    pass



class IngredientRead(IngredientBase, ModelReadSchemaWithID):
    """Schema for reading an existing ingredient."""
    created_at: datetime
    updated_at: datetime