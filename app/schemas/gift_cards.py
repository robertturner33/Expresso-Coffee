from pydantic import Field, BeforeValidator
from datetime import date
from typing import Annotated
from ..utils.date_time import format_date_as_string
from ..validators import number_validator, regex_validator
from .base import (
    ModelCreateSchema,
    ModelReadSchemaWithIDDates,
    ModelUpdateSchema,
    PlainSerializer,
    ModelGetSchema,
)


class GiftCardCreate(ModelCreateSchema):
    code: Annotated[
        str,
        BeforeValidator(
            lambda v: regex_validator(
                v, pattern=r"^[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}$"
            )
        ),
    ] = Field()
    initial_balance: Annotated[
        float,
        BeforeValidator(
            lambda v: number_validator(
                v,
                precision=2,
                allow_zero=False,
                allow_negative=False,
                cb=lambda x: x % 5 == 0,
            )
        ),
    ] = Field()
    remaining_balance: Annotated[
        float,
        BeforeValidator(
            lambda v: number_validator(
                v, precision=2, allow_zero=True, allow_negative=False
            )
        ),
    ] = Field()
    active: bool = Field(default=True)


class GiftCardUpdate(ModelUpdateSchema):
    code: Annotated[
        str | None,
        BeforeValidator(
            lambda v: regex_validator(
                v, pattern=r"^[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}$"
            )
        ),
    ] = Field(default=None)
    initial_balance: Annotated[
        float | None,
        BeforeValidator(
            lambda v: number_validator(
                v,
                precision=2,
                allow_zero=False,
                allow_negative=False,
                cb=lambda x: x % 5 == 0,
            )
        ),
    ] = Field(default=None)
    remaining_balance: Annotated[
        float | None,
        BeforeValidator(
            lambda v: number_validator(
                v, precision=2, allow_zero=True, allow_negative=False
            )
        ),
    ] = Field(default=None)


class GiftCardGet(ModelGetSchema):
    code: str | None
    id: int | None


class GiftCardRead(ModelReadSchemaWithIDDates):
    code: str = Field()
    purchase_date: Annotated[date, PlainSerializer(format_date_as_string)] = Field()
    initial_balance: float = Field()
    remaining_balance: float = Field()
    active: bool = Field()
