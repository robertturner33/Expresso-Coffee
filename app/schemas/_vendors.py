"""Module containing all vendor data objects"""

from typing import Annotated, Self

from pydantic import AfterValidator, BeforeValidator, model_validator

from ..validators import (
    email_validator,
    name_validator,
    phone_number_validator,
    zip_code_validator,
    non_empty_str_validator
)
from .base import Field, ModelCreateSchema, ModelReadSchema, ModelReadSchemaWithIDDates


class VendorAddressCreate(ModelCreateSchema):
    street: Annotated[str, AfterValidator(non_empty_str_validator)] = Field()
    unit: str | None = Field(default=None)
    city: Annotated[str, AfterValidator(non_empty_str_validator)] = Field()
    state: Annotated[str, AfterValidator(non_empty_str_validator)] = Field()
    zip: Annotated[str, AfterValidator(zip_code_validator)] = Field()


class VendorAddressRead(ModelReadSchema):
    street: str = Field()
    unit: str | None = Field(default=None)
    city: str = Field()
    state: str = Field()
    zip: str = Field()


class VendorContactCreate(ModelCreateSchema):
    name: Annotated[str, AfterValidator(name_validator)] = Field()
    phone: Annotated[str | None, AfterValidator(phone_number_validator)] = Field(default=None)
    email: Annotated[str | None, AfterValidator(email_validator)] = Field(default=None)
    title: Annotated[str, AfterValidator(non_empty_str_validator)] = Field()

    @model_validator(mode="after")
    def validate(self) -> Self:
        if not (self.phone or self.email):
            raise ValueError("Must provide email or phone number for contact.")
        return self


class VendorContactRead(ModelReadSchema):
    name: str = Field()
    phone: str | None = Field(default=None)
    email: str | None = Field(default=None)
    title: str = Field()

class VendorCreateSchema(ModelCreateSchema):
    @staticmethod
    def _to_list(l):
        if not isinstance(l, list):
            l = [l]
        if not len(l):
            raise ValueError("Must contain at least one value.")
        return l
    name: str = Field()
    addresses: Annotated[list[VendorAddressCreate], BeforeValidator(_to_list)] = Field()
    contacts: Annotated[list[VendorContactCreate], BeforeValidator(_to_list)] = Field()

class VendorReadSchema(ModelReadSchemaWithIDDates):
    name: str = Field()
    addresses: list[VendorAddressRead] = Field()
    contacts: list[VendorContactRead] = Field()
