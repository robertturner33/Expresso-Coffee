from typing import Annotated
from pydantic import BeforeValidator,Field
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates
from .products import ProductItemReadSchema
from ..validators import name_validator, email_validator, number_validator, phone_number_validator


class CustomerCreateSchema(ModelCreateSchema):
    first_name: Annotated[str, BeforeValidator(lambda v: name_validator(v, max_len=50))] = Field()
    last_name: Annotated[str, BeforeValidator(lambda v: name_validator(v, max_len=50))] = Field()
    email: Annotated[str, BeforeValidator(email_validator)] = Field()
    phone_number: Annotated[str, BeforeValidator(phone_number_validator)]
    lifetime_spent: Annotated[float, BeforeValidator(lambda v: number_validator(v, allow_negative=False))]

class CustomerReadSchema(ModelReadSchemaWithIDDates):
    first_name: str = Field()
    last_name: str = Field()
    email: str = Field()
    active: bool = Field()
    lifetime_spent: float = Field()
    cart: list[ProductItemReadSchema] = Field()
    phone_number: str= Field()
