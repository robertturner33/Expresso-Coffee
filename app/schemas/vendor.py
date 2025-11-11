from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    ValidationInfo,
)
from typing import Optional, List
from datetime import datetime
from typing import Annotated
from sqlalchemy.orm import validates

AlphanumericStr = Annotated[str, Field(max_length=100, pattern=r"^[a-zA-Z0-9\s']+$")]
PhoneNumber = Annotated[str, Field(pattern=r"^\d{10}$")]
CompanyName = Annotated[str, Field(pattern=r"^[A-Za-z0-9' ]{1,100}$", max_length=100)]


class AddressCreate(BaseModel):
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
    name: AlphanumericStr
    email: Optional[EmailStr] = None
    title: str
    phone: Optional[PhoneNumber] = None

    @field_validator("phone", mode="after")
    def check_email_or_phone(cls, v, info: ValidationInfo):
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
    company_name: CompanyName
    addresses: List[AddressCreate]
    contacts: List[ContactCreate]

    @validates("contacts")
    def validate_contact_count(self, key, contact):
        """
        Validator to limit the number of contacts to 3.
        This is called when appending to the 'contacts' list.
        """
        if len(self.contacts) >= 3:
            raise ValueError(
                f"Vendor '{self.company_name}' cannot have more than 3 contacts."
            )
        return contact


class VendorRead(BaseModel):
    id: int
    company_name: CompanyName
    addresses: List[AddressRead]
    contacts: List[ContactRead]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
