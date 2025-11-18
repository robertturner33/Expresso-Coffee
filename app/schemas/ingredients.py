from typing import Optional, Literal, Annotated
from datetime import datetime
from decimal import Decimal
from pydantic import Field, field_validator
from app.schemas.base import ModelCreateSchema, ModelReadSchemaWithID
import re

VALID_UNITS = Literal["g", "lbs", "c", "oz", "fl_oz", "L", "pt", "qt"]


class IngredientBase(ModelCreateSchema):
    name: Annotated[
        str,
        Field(
            min_length=1,
            max_length=100,
            description="Maximum 100 alphanumeric characters, spaces, and apostrophes"
        )
    ]
    active: Annotated[bool, Field(description="Required boolean flag")]
    purchasing_cost: Annotated[
        Decimal,
        Field(
            gt=0,
            description="Price with two decimal precision"
        )
    ]
    unit_amount: Annotated[
        Decimal,
        Field(
            gt=0,
            description="Amount with two decimal precision"
        )
    ]
    unit_of_measure: Annotated[
        VALID_UNITS,
        Field(
            description="One of: g (gram), lbs (pounds), c (cup), oz (dry ounce), fl_oz (fluid oz), L (liter), pt (pint), qt (quart)"
        )
    ]
    allergens: Annotated[
        Optional[str],
        Field(
            default=None,
            description="Comma-separated list of allergen words"
        )
    ]

    @field_validator('name', mode='before')
    @classmethod
    def normalize_name(cls, v: str) -> str:
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator('name', mode='after')
    @classmethod
    def validate_name(cls, v: str) -> str:
        if len(v) > 100:
            raise ValueError('String_should_have_at_most_100_characters')
        if not re.match(r"^[a-zA-Z0-9\s']+$", v):
            raise ValueError('string_does_not_match_pattern')
        return v

    @field_validator('unit_of_measure', mode='after')
    @classmethod
    def validate_unit(cls, v: str) -> str:
        allowed = {"g", "lbs", "c", "oz", "fl_oz", "L", "pt", "qt"}
        if v not in allowed:
            raise ValueError("Input_should_be_'g',_'lbs',_'c',_'oz',_'fl_oz',_'L',_'pt'_or_'qt'")
        return v

    @field_validator('purchasing_cost', 'unit_amount', mode='after')
    @classmethod
    def validate_two_decimal_places(cls, v: Decimal) -> Decimal:
        try:
            exp_raw = int(v.as_tuple().exponent)
            exp = -exp_raw if exp_raw < 0 else 0
        except Exception:
            raise ValueError('ensure_that_there_are_no_more_than_2_decimal_places')
        if exp > 2:
            raise ValueError('ensure_that_there_are_no_more_than_2_decimal_places')
        return v

    @field_validator('allergens', mode='after')
    @classmethod
    def validate_allergens(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        parts = [p.strip() for p in v.split(',')]
        if not all(p.replace(' ', '').isalpha() for p in parts if p):
            raise ValueError("Allergens_must_be_words_separated_by_commas")
        return v



class IngredientCreate(IngredientBase):
    """Schema for creating a new ingredient."""
    pass



class IngredientRead(IngredientBase, ModelReadSchemaWithID):
    """Schema for reading an existing ingredient."""
    created_at: datetime
    updated_at: datetime