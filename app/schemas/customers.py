from typing import Annotated
from pydantic import BeforeValidator, Field, model_validator
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelUpdateSchema
from .products import ProductItemReadSchema
from ..validators import (
    name_validator,
    email_validator,
    phone_number_validator,
    number_validator,
)
from ..exceptions import UnprocessableEntityError


class CustomerCreateSchema(ModelCreateSchema):
    first_name: Annotated[
        str, BeforeValidator(lambda v: name_validator(v, max_len=50))
    ] = Field()
    last_name: Annotated[
        str, BeforeValidator(lambda v: name_validator(v, max_len=50))
    ] = Field()
    email: Annotated[str, BeforeValidator(email_validator)] = Field()
    phone_number: Annotated[str, BeforeValidator(phone_number_validator)]


class CustomerReadSchema(ModelReadSchemaWithIDDates):
    first_name: str = Field()
    last_name: str = Field()
    email: str = Field()
    active: bool = Field()
    lifetime_spent: float = Field()
    cart: list[ProductItemReadSchema] = Field()
    phone_number: str = Field()


class CustomerUpdateSchema(ModelUpdateSchema):
    first_name: Annotated[
        str | None, BeforeValidator(lambda v: name_validator(v, max_len=50))
    ] = None
    last_name: Annotated[
        str | None, BeforeValidator(lambda v: name_validator(v, max_len=50))
    ] = None
    email: Annotated[str | None, BeforeValidator(email_validator)] = None
    phone_number: Annotated[str | None, BeforeValidator(phone_number_validator)] = None
    lifetime_spent: Annotated[
        float | None,
        BeforeValidator(
            lambda v: number_validator(v, allow_negative=False, precision=2)
        ),
    ] = None

    @model_validator(mode="before")
    def at_least_one_field_provided(cls, values: dict) -> dict:
        if not any(value is not None for value in values.values()):
            raise UnprocessableEntityError(
                "At least one field must be provided for update."
            )
        return values


class CustomerPatchSchema(CustomerUpdateSchema):
    @model_validator(mode="before")
    def vaidate_entries(cls, values: dict) -> dict:
        entries_len = len([value for value in values.values() if value is not None])
        if entries_len == 0:
            raise UnprocessableEntityError(
                "At least one field must be provided for update."
            )
        if entries_len > 1:
            raise UnprocessableEntityError("Only one field can be updated at a time.")
        return values
