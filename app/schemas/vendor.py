from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    ValidationInfo,
)
from typing import Optional, List, Annotated
from datetime import datetime
import re

AlphanumericStr = Annotated[str, Field(max_length=100, pattern=r"^[a-zA-Z0-9\s']+$")]
PhoneNumber = Annotated[str, Field(pattern=r"^\d{10}$")]
CompanyName = Annotated[str, Field(pattern=r"^[A-Za-z0-9' ]{1,100}$", max_length=100)]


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

    name: AlphanumericStr
    email: Optional[EmailStr] = None
    title: str
    phone_number: Optional[str] = None

    @field_validator("phone_number")
    def valid_phone(cls, v: Optional[str]):
        """Validate that phone_number, if provided, is exactly 10 digits."""
        if v is None:
            return v
        pattern = r"^\d{10}$"
        if not re.fullmatch(pattern, v):
            raise ValueError("Phone number must be 10 digits")
        return v

    @field_validator("phone_number", mode="after")
    def check_email_or_phone(cls, v, info: ValidationInfo):
        """Ensure at least one of email or phone is provided for the contact.

        The validator accesses other parsed fields through `info.data`.
        Raises ValueError when both are missing.
        """

        email_value = info.data.get("email")

        if v is None and email_value is None:
            raise ValueError(
                "You must provide either an email address or a phone number for the contact."
            )
        return v


class ContactRead(BaseModel):
    id: int
    name: AlphanumericStr
    email: Optional[EmailStr]
    title: str
    phone_number: Optional[str] = None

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

    company_name: CompanyName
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
    company_name: CompanyName
    addresses: List[AddressRead]
    contacts: List[ContactRead]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
