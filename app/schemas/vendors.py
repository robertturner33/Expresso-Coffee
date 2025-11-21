from pydantic import (
    BaseModel,
    ConfigDict,
    field_validator,
    ValidationInfo,
    model_validator,
    BeforeValidator,
)
from typing import Optional, List, Annotated
from datetime import datetime
from ..validators import name_validator, email_validator, phone_number_validator


class AddressCreate(BaseModel):
    """Schema used when creating an address for a vendor.

    Fields:
    - street: street address (required)
    - unit: optional apartment/unit string
    - city, state, zip: basic locality fields (all required)
    """

    street: str
    unit: Optional[str] = None
    city: str
    state: str
    zip: str


class AddressRead(BaseModel):
    """Address model returned by the API / repository.

    Fields:
    - `id`: integer primary key for the persisted address
    - `street`, `unit`, `city`, `state`, `zip`: address components

    Uses `model_config = ConfigDict(from_attributes=True)` so instances
    constructed from ORM objects map attributes correctly.
    """

    id: int
    street: str
    unit: Optional[str] = None
    city: str
    state: str
    zip: str

    model_config = ConfigDict(from_attributes=True)


class ContactCreate(BaseModel):
    """Schema for creating a contact tied to a vendor.

    Fields:
    - `name`: alphanumeric (max 100 chars)
    - `email`: optional, validated as `EmailStr`
    - `title`: job/title at the vendor (string)
    - `phone_number`: optional 10-digit string (digits only)

    Validation rules:
    - Either `email` or `phone_number` must be provided. The validator is
      applied with `mode="after"` so both fields are available to the
      check.
    - The `phone_number` field is validated against a 10-digit pattern.
    """

    name: Annotated[str, BeforeValidator(name_validator)]
    email: Annotated[Optional[str], BeforeValidator(email_validator)] = None
    title: str
    phone_number: Annotated[Optional[str], BeforeValidator(phone_number_validator)] = (
        None
    )

    @model_validator(mode="after")
    def check_email_or_phone(self):

        if not self.email and not self.phone_number:
            raise ValueError(
                "You must provide either an email address or a phone number for the contact."
            )

        return self


class ContactRead(BaseModel):
    id: int
    name: Annotated[str, BeforeValidator(name_validator)]
    email: Annotated[Optional[str], BeforeValidator(email_validator)] = None
    title: str
    phone_number: Annotated[Optional[str], BeforeValidator(phone_number_validator)] = (
        None
    )

    model_config = ConfigDict(from_attributes=True)


class VendorCreate(BaseModel):
    """Input schema for creating a Vendor.

    Fields:
    - `company_name`: validated `CompanyName` (regex + max length)
    - `addresses`: list of `AddressCreate` instances (business logic may
      require at least one address)
    - `contacts`: list of `ContactCreate` instances; a validator enforces a
      maximum of 3 contacts.
    """

    company_name: Annotated[str, BeforeValidator(name_validator)]
    addresses: List[AddressCreate]
    contacts: List[ContactCreate]

    @field_validator("contacts", mode="after")
    @classmethod
    def validate_contact_count(
        cls, v: List[ContactCreate], info: ValidationInfo
    ) -> List[ContactCreate]:
        """Validator to limit the number of contacts to 3.

        Runs after the list of contacts has been successfully parsed so the
        full list length can be inspected. Raises ValueError when limit is
        exceeded; includes company_name (if available) in the message.
        """
        limit = 3
        if len(v) > limit:
            company_name = info.data.get("company_name", "This Vendor")
            raise ValueError(
                f"Vendor '{company_name}' cannot have more than {limit} contacts."
            )

        return v


class VendorRead(BaseModel):
    """Schema returned by the API / repository for a persisted Vendor.

    Includes identifiers and timestamps and uses Read variants for nested
    objects so ORM -> schema population via attribute access works.
    """

    id: int
    company_name: Annotated[str, BeforeValidator(name_validator)]
    addresses: List[AddressRead]
    contacts: List[ContactRead]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class VendorUpdate(BaseModel):
    """Schema for partial updates to a Vendor (PATCH semantics).

    All fields are optional so callers may provide only the fields they
    wish to change. Validators re-use existing field validators where
    appropriate and only run when the corresponding value is provided.
    """

    company_name: Annotated[Optional[str], BeforeValidator(name_validator)] = None
    addresses: Optional[List[AddressCreate]] = None
    contacts: Optional[List[ContactCreate]] = None

    @field_validator("contacts", mode="after")
    @classmethod
    def validate_contact_count(
        cls, v: Optional[List[ContactCreate]], info: ValidationInfo
    ):
        if v is None:
            return v
        limit = 3
        if len(v) > limit:
            company_name = info.data.get("company_name", "This Vendor")
            raise ValueError(
                f"Vendor '{company_name}' cannot have more than {limit} contacts."
            )
        return v
