from typing import Annotated
from pydantic import BeforeValidator, Field, model_serializer, model_validator

from app.schemas.products import ProductReadSchema
from .base import (
    ModelCreateSchema,
    ModelReadSchema,
    ModelReadSchemaWithIDDates,
    ModelUpdateSchema,
    ItemQuantitySchema,
)
from ..validators import (
    name_validator,
    email_validator,
    number_validator,
    phone_number_validator,
    length_validator,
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
    cart: "CustomerCartReadSchema" = Field()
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


class CustomerCartUpdateSchema(ModelUpdateSchema):
    products: Annotated[
        list[ItemQuantitySchema] | None,
        BeforeValidator(lambda x: length_validator(x, min_len=1)),
    ] = None


class CustomerCartReadSchema(ModelReadSchema):
    products: list[ProductReadSchema] = Field()
    product_list: list[ItemQuantitySchema] = Field()

    def model_dump(self, *args, **kwargs) -> dict:
        return self.serialize_purchase(super().model_dump(*args, **kwargs))

    @model_serializer(mode="wrap")
    def serialize_purchase(self, handler) -> dict:
        return self.serialize_data(handler(self))

    def serialize_data(self, data: dict) -> dict:
        product_list = data.pop("product_list", [])
        for idx, product_item in enumerate(product_list):
            product_item["name"] = self.products[idx].name
            product_item["sale_price"] = self.products[idx].sale_price

        data["products"] = product_list
        return data


class CustomerPatchSchema(ModelUpdateSchema): ...
