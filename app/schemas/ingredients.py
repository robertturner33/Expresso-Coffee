from typing import Optional, Literal
from datetime import datetime
from decimal import Decimal
from pydantic import Field, field_validator, BeforeValidator
from app.schemas.base import ModelCreateSchema, ModelReadSchemaWithID
import re

# Valid units of measure
VALID_UNITS = Literal["g", "lbs", "c", "oz", "fl oz", "L", "pt", "qt"]

# Convert float to Decimal for exact decimal precision
FloatToDecimal = BeforeValidator(lambda x: Decimal(str(float(x))))

class IngredientBase(ModelCreateSchema):
    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        pattern=r'^[a-zA-Z0-9\s\']+$',
        description="Maximum 100 alphanumeric characters, spaces, and apostrophes"
    )
    active: bool = Field(..., description="Required boolean flag")
    purchasing_cost: Decimal = Field(
        ...,
        decimal_places=2,
        gt=0,
        json_schema_extra={"type": "number"},
        description="Price with two decimal precision"
    )
    unit_amount: Decimal = Field(
        ...,
        decimal_places=2,
        gt=0,
        json_schema_extra={"type": "number"},
        description="Amount with two decimal precision"
    )
    unit_of_measure: VALID_UNITS = Field(
        ...,
        description="One of: g (gram), lbs (pounds), c (cup), oz (dry ounce), fl oz(fluid oz), L (liter), pt (pint), qt (quart)"
    )
    allergens: Optional[str] = Field(
        None,
        description="Comma-separated list of allergen words"
    )

    @field_validator('allergens')
    @classmethod
    def validate_allergens(cls, v):
        if v is None:
            return v
        # Split by commas and check that each part is a word
        parts = [p.strip() for p in v.split(',')]
        if not all(p.replace(' ', '').isalpha() for p in parts if p):
            raise ValueError("Allergens must be words separated by commas")
        return v



class IngredientCreate(IngredientBase):
    """Schema for creating a new ingredient."""
    pass



class IngredientRead(IngredientBase, ModelReadSchemaWithID):
    """Schema for reading an existing ingredient."""
    pass