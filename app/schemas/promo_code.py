from pydantic import (
    BeforeValidator,
    Field,
)
from datetime import date
from typing import Annotated
from ..validators import (
    date_time_validator,
    float_validator,
    regex_validator,
)
from ..enums import PromoCodeType
from .base import (
    ModelCreateSchema,
    ModelReadSchemaWithIDDates,
    PlainSerializer,
    ModelGetSchema,
)
from ..utils.date_time import format_date_as_string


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
