from pydantic import (
    BeforeValidator,
    Field,
    model_validator
)
from datetime import date
from typing import Annotated, Self
from ..validators import (
    date_time_validator,
    number_validator,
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
            lambda x: number_validator(
                x, precision=2, allow_negative=False, allow_zero=False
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
            lambda x: number_validator(
                x, precision=2, allow_negative=False, allow_zero=False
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
    id: Annotated[int, BeforeValidator(lambda v: number_validator(v, allow_negative=False, allow_zero=False))] | None = None
    name: Annotated[
        str | None,
        BeforeValidator(lambda v: regex_validator(v, pattern=r"^[A-Za-z][A-Za-z0-9]*$")),
    ] = None

    @model_validator(mode="after")
    def check_param(self) -> Self:
        """Ensure at least one of `id` or `name` is provided.

        If both are provided, `name` takes precedence.

        Raises:
            ValueError: if neither `id` nor `name` is provided.
        """
        if not self.id and not self.name:
            raise UnprocessableEntityError("Either 'id' or 'name' must be provided.")
        
        if self.name and self.id:
            raise UnprocessableEntityError("Provide only one of 'id' or 'name'; 'name' takes precedence.")
        return self

    def get_param(self) -> int | str:
        """Return the appropriate parameter for promo code retrieval.

        If both `id` and `name` are provided, `name` takes precedence.

        Returns:
            int | str: The `name` if provided, else the `id`.
        """
        return self.name or self.id #type: ignore
