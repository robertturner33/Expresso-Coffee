from datetime import datetime
from typing import Annotated
from pydantic import BeforeValidator, AfterValidator, Field
from .base import ModelCreateSchema, ModelReadSchema, ModelReadSchemaWithIDDates
from .products import ProductItemReadSchema
from ..validators import name_validator, email_validator, phone_number_validator, float_validator


class CustomerCreateSchema(ModelCreateSchema):
    first_name: Annotated[str, BeforeValidator(name_validator)] = Field()
    last_name: Annotated[str, BeforeValidator(name_validator)] = Field()
    email: Annotated[str, BeforeValidator(email_validator)] = Field()
    phone_number: Annotated[str, BeforeValidator(phone_number_validator)]
    lifetime_spent: Annotated[float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))]

class CustomerReadSchema(ModelReadSchemaWithIDDates):
    first_name: str = Field()
    last_name: str = Field()
    email: str = Field()
    active: bool = Field()
    lifetime_spent: float = Field()
    cart: list[ProductItemReadSchema] = Field()
