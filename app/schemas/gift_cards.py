from pydantic import Field, BeforeValidator, model_validator
from datetime import date
from typing import Annotated, Self
from ..utils.date_time import format_date_as_string
from ..validators import number_validator, regex_validator
from .base import (
    ModelCreateSchema,
    ModelReadSchemaWithIDDates,
    ModelUpdateSchema,
    PlainSerializer,ModelGetSchema
)
from ..exceptions import UnprocessableEntityError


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

class GiftCardGetSchema(ModelGetSchema):
    id: Annotated[int, BeforeValidator(lambda v: number_validator(v, allow_negative=False, allow_zero=False))] | None = None
    code: Annotated[
        str| None,
        BeforeValidator(
            lambda v: regex_validator(
                v, pattern=r"^[A-Za-z0-9]{4}(?:-[A-Za-z0-9]{4}){3}$"
            )
        ),
    ] = None
    @model_validator(mode="after")
    def check_param(self) -> Self:
        """Ensure at least one of `id` or `code` is provided.

        If both are provided, `code` takes precedence.

        Raises:
            ValueError: if neither `id` nor `code` is provided.
        """
        if not self.id and not self.code:
            raise UnprocessableEntityError("Either 'id' or 'code' must be provided.")
        
        if self.code and self.id:
            raise UnprocessableEntityError("Provide only one of 'id' or 'code'; 'code' takes precedence.")
        return self

    def get_param(self) -> int | str:
        """Return the appropriate parameter for promo code retrieval.

        If both `id` and `name` are provided, `name` takes precedence.

        Returns:
            int | str: The `code` if provided, else the `id`.
        """
        return self.code or self.id #type: ignore

class GiftCardRead(ModelReadSchemaWithIDDates):
    code: str = Field()
    purchase_date: Annotated[date, PlainSerializer(format_date_as_string)] = Field()
    initial_balance: float = Field()
    remaining_balance: float = Field()
    active: bool = Field()
