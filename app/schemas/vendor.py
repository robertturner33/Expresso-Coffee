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
    - name: alphanumeric, max length 100
    - email: optional validated EmailStr
    - title: job/title at the vendor (string)
    - phone: optional 10-digit string

    Validation:
    - Either `email` or `phone` must be present. The validator runs in
      `mode="after"` so both fields are available for the check.
    """

    name: AlphanumericStr
    email: Optional[EmailStr] = None
    title: str
    phone: Optional[PhoneNumber] = None

    @field_validator("phone", mode="after")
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
    phone: Optional[PhoneNumber]

    model_config = ConfigDict(from_attributes=True)


class VendorCreate(BaseModel):
    """Input schema for creating a Vendor.

    Fields:
    - company_name: validated CompanyName (alphanumeric and punctuation as
      allowed by the regex)
    - addresses: list of AddressCreate (at least one expected by business
      rules elsewhere)
    - contacts: list of ContactCreate with an enforced limit of 3 contacts.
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
