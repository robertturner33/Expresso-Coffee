
from pydantic import (
    BeforeValidator,
    Field,
    model_validator,
)
from datetime import date
from typing import Annotated
from ..validators import (
    date_time_validator,
    float_validator,
    regex_validator,
)
from ..enums import PromoCodeType
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, PlainSerializer, ModelGetSchema
from ..utils.date_time import format_date_as_string
from ..exceptions import UnprocessableEntityError

class PromoCreate(ModelCreateSchema):
    name: Annotated[
        str, BeforeValidator(lambda v: regex_validator(v, pattern=r"^[A-Z][A-Z0-9]*$"))
    ] = Field(min_length=1, max_length=25)

    description: Annotated[
        str,
        BeforeValidator(
            lambda v: regex_validator(v, pattern=r"^[A-Za-z0-9 .,!?:%;/()$]+$")
        ),
    ] = Field(min_length=1, max_length=75)

    type: PromoCodeType = Field()

    amount: Annotated[
        float,
        BeforeValidator(
            lambda x: float_validator(
                x, precision=2, allow_negative=False, none_zero=False
            )
        ),
    ] = Field()

    start_date: Annotated[
        date, BeforeValidator(lambda v: date_time_validator(v, convert_to_date=True))
    ] = Field()
    end_date: Annotated[
        date, BeforeValidator(lambda v: date_time_validator(v, convert_to_date=True))
    ] = Field()

    minimum_purchase_amount: Annotated[
        float,
        BeforeValidator(
            lambda x: float_validator(
                x, precision=2, allow_negative=False, none_zero=False
            )
        ),
    ] = Field()

    @model_validator(mode="after")
    def validate_business_rules(self) -> "PromoCreate":
        """Validate business rules: dates and amount based on type.

        Returns the validated instance or raises ValueError when validation fails.
        """
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")

        if self.type == PromoCodeType.PERCENT:
            if not float(self.amount).is_integer():
                raise ValueError(
                    "Amount must be a whole number when type is 'percent'."
                )
        elif self.type == PromoCodeType.FLAT:
            if round(self.amount, 2) != self.amount:
                raise ValueError(
                    "Amount only supports two decimal precision when type is 'flat'."
                )

        return self
class PromoCodeRead(ModelReadSchemaWithIDDates):
    name: str = Field()
    description: str = Field()
    type: PromoCodeType = Field()
    amount: float = Field()
    start_date: Annotated[date, PlainSerializer(format_date_as_string)] = Field()
    end_date: Annotated[date, PlainSerializer(format_date_as_string)] = Field()
    minimum_purchase_amount: float = Field()

class PromoCodeGetSchema(ModelGetSchema):
    id: int | None = None
    name: str | None = None


    @model_validator(mode="after")
    def at_least_one(self):
        if self.id is None and self.name is None:
            raise UnprocessableEntityError("Either 'id' or 'name' must be provided as a query paramater")
        
        if self.id and self.name:
            raise UnprocessableEntityError("Only one of 'id' or 'name' can be provided as a query paramater")
        return self