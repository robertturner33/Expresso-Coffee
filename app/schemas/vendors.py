from typing import Annotated, Self
from pydantic import AfterValidator, BeforeValidator, model_validator
from ..validators import (
    email_validator,
    name_validator,
    phone_number_validator,
    zip_code_validator,
    length_validator,
)
from .base import Field, ModelCreateSchema, ModelReadSchema, ModelReadSchemaWithIDDates, ModelUpdateSchema


class VendorAddressCreate(ModelCreateSchema):
    street: Annotated[str, BeforeValidator(lambda x: length_validator(x, min_len=1))] = Field()
    unit: Annotated[str | None, BeforeValidator(lambda x: length_validator(x, min_len=1))] = Field(
        default=None
    )
    city: Annotated[str, BeforeValidator(lambda x: length_validator(x, min_len=1))] = Field()
    state: Annotated[str, BeforeValidator(lambda x: length_validator(x, min_len=1))] = Field()
    zip: Annotated[str, BeforeValidator(zip_code_validator)] = Field()


class VendorAddressRead(ModelReadSchema):
    street: str = Field()
    unit: str | None = Field(default=None)
    city: str = Field()
    state: str = Field()
    zip: str = Field()


class VendorContactCreate(ModelCreateSchema):
    name: Annotated[str, AfterValidator(lambda x: name_validator(x, max_len=50))] = Field()
    phone_number: Annotated[str | None, AfterValidator(phone_number_validator)] = Field(
        default=None
    )
    email: Annotated[str | None, AfterValidator(email_validator)] = Field(default=None)
    title: Annotated[str, AfterValidator(lambda x: length_validator(x, min_len=1))] = Field()

    @model_validator(mode="after")
    def validate(self) -> Self:
        if not (self.phone_number or self.email):
            raise ValueError("Must provide email or phone number for contact.")
        return self


class VendorContactRead(ModelReadSchema):
    name: str = Field()
    phone_number: str | None = Field(default=None)
    email: str | None = Field(default=None)
    title: str = Field()


class VendorCreate(ModelCreateSchema):
    company_name: str = Field()
    addresses: Annotated[
        list[VendorAddressCreate], 
        BeforeValidator(lambda x: length_validator(x, min_len=1, max_len=3))
    ] = Field()
    contacts: Annotated[
        list[VendorContactCreate],
        BeforeValidator(lambda x: length_validator(x, min_len=1, max_len=3))
    ] = Field()



class VendorRead(ModelReadSchemaWithIDDates):
    company_name: str = Field()
    addresses: list[VendorAddressRead] = Field()
    contacts: list[VendorContactRead] = Field()


class VendorUpdate(ModelUpdateSchema):
    """Schema for partial updates to a Vendor (PATCH semantics).

    Fields are optional — only provided values will be applied.
    """

    company_name: Annotated[str | None, BeforeValidator(name_validator)] = Field(
        default=None
    )
    addresses: Annotated[
        list[VendorAddressCreate] | None, 
        BeforeValidator(lambda x: length_validator(x, min_len=1, max_len=3))
    ] = Field(default=None)
    contacts: Annotated[
        list[VendorContactCreate] | None, 
        BeforeValidator(lambda x: length_validator(x, min_len=1, max_len=3))
    ] = Field(default=None)

