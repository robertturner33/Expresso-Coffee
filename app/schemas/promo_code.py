from pydantic import (
    BaseModel,
    BeforeValidator,
    Field,
    model_validator,
    field_validator,
)
from datetime import date, datetime
from typing import Annotated, Self
from ..validators import (
    date_format_validator,
    float_validator,
    promo_code_name_validator,
    promo_desc_validator,
    promo_card_amount_validator,
)
from ..enums import PromoCodeType


class PromoCreate(BaseModel):
    name: Annotated[str, BeforeValidator(promo_code_name_validator)] = Field(
        min_length=1, max_length=25
    )
    description: Annotated[str, BeforeValidator(promo_desc_validator)]
    type: PromoCodeType = Field()
    amount: float = Field()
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

    @field_validator("amount", mode="after")
    @classmethod
    def validate_amount(cls, value: float, info) -> float:
        """Validate amount according to type-specific rules using promo_card_amount_validator."""
        return promo_card_amount_validator(value, info)

    @model_validator(mode="after")
    def check_dates(self) -> "PromoCreate":
        """Ensure that end_date is after start_date.
        Returns the validated instance or raises ValueError when dates are invalid."""
        if self.end_date < self.start_date:
            raise ValueError("end_date must be after start_date")
        return self


class PromoCodeRead(PromoCreate):
    model_config = {"from_attributes": True}
    id: int
    created_at: datetime
    updated_at: datetime
