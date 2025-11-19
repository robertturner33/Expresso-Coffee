from pydantic import BaseModel, BeforeValidator, AfterValidator, Field, model_validator
from datetime import date, datetime
from typing import Annotated, Self
from ..validators import (
    date_format_validator,
    float_validator,
    promo_code_name_validator,
    promo_desc_validator,
)
from ..enums import PromoCodeType


class PromoCreate(BaseModel):
    name: Annotated[str, BeforeValidator(promo_code_name_validator)] = Field(
        min_length=1, max_length=25
    )
    description: Annotated[str, BeforeValidator(promo_desc_validator)]
    type: PromoCodeType = Field()
    amount: Annotated[
        float,
        BeforeValidator(
            lambda x: float_validator(
                x, precision=2, allow_negative=False, none_zero=True
            )
        ),
    ] = Field()
    start_date: Annotated[date, BeforeValidator(date_format_validator)] = Field()
    end_date: Annotated[date, BeforeValidator(date_format_validator)] = Field()
    minimum_purchase_amount: Annotated[
        float,
        BeforeValidator(
            lambda x: float_validator(
                x, precision=2, allow_negative=False, none_zero=True
            )
        ),
    ] = Field()


@model_validator(mode="after")
def check_dates(cls: Self) -> Self:
    """Ensure that end_date is after start_date.
    args:
        cls (Self): The PromoCreate instance to validate.
        returns:
            Self: The validated PromoCreate instance."""
    if cls.end_date < cls.start_date:
        raise ValueError("end_date must be after start_date")
    return cls


class PromoCodeRead(PromoCreate):
    model_config = {"from_attributes": True}
    id: int
    created_at: datetime
    updated_at: datetime
