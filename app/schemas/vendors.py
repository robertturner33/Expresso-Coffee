from typing import Annotated, Self
from pydantic import AfterValidator, BeforeValidator, model_validator
from ..validators import (
    email_validator,
    name_validator,
    phone_number_validator,
    zip_code_validator,
    non_empty_str_validator,
)
from .base import Field, ModelCreateSchema, ModelReadSchema, ModelReadSchemaWithIDDates


class VendorAddressCreate(ModelCreateSchema):
    street: Annotated[str, BeforeValidator(non_empty_str_validator)] = Field()
    unit: Annotated[str | None, BeforeValidator(non_empty_str_validator)] = Field(
        default=None
    )
    city: Annotated[str, BeforeValidator(non_empty_str_validator)] = Field()
    state: Annotated[str, BeforeValidator(non_empty_str_validator)] = Field()
    zip: Annotated[str, BeforeValidator(zip_code_validator)] = Field()


class VendorAddressRead(ModelReadSchema):
    street: str = Field()
    unit: str | None = Field(default=None)
    city: str = Field()
    state: str = Field()
    zip: str = Field()


class VendorContactCreate(ModelCreateSchema):
    name: Annotated[str, AfterValidator(name_validator)] = Field()
    phone_number: Annotated[str | None, AfterValidator(phone_number_validator)] = Field(
        default=None
    )
    email: Annotated[str | None, AfterValidator(email_validator)] = Field(default=None)
    title: Annotated[str, AfterValidator(non_empty_str_validator)] = Field()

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
    @staticmethod
    def _to_list(l):
        if not isinstance(l, list):
            l = [l]
        if not len(l):
            raise ValueError("Must contain at least one value.")
        return l

    company_name: str = Field()
    addresses: Annotated[list[VendorAddressCreate], BeforeValidator(_to_list)] = Field()
    contacts: Annotated[list[VendorContactCreate], BeforeValidator(_to_list)] = Field()

    @model_validator(mode="after")
    def validate_contact_count(self) -> Self:
        limit = 3
        if len(self.contacts) > limit:
            raise ValueError(
                f"Vendor '{self.company_name}' cannot have more than {limit} contacts."
            )
        return self


class VendorRead(ModelReadSchemaWithIDDates):
    company_name: str = Field()
    addresses: list[VendorAddressRead] = Field()
    contacts: list[VendorContactRead] = Field()


class VendorUpdate(ModelReadSchema):
    """Schema for partial updates to a Vendor (PATCH semantics).

    Fields are optional — only provided values will be applied.
    """

    company_name: Annotated[str | None, BeforeValidator(name_validator)] = Field(
        default=None
    )
    addresses: list[VendorAddressCreate] | None = Field(default=None)
    contacts: list[VendorContactCreate] | None = Field(default=None)

    @model_validator(mode="after")
    def validate_contacts(self) -> Self:
        """
        Validates and makes sure that no more than 3 contacts are added.
        """
        if self.contacts is None:
            return self
        limit = 3
        if len(self.contacts) > limit:
            company_name = self.company_name or "This Vendor"
            raise ValueError(
                f"Vendor '{company_name}' cannot have more than {limit} contacts."
            )
        return self
