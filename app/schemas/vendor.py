from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from typing import Annotated

AlphanumericStr = Annotated[str, Field(pattern=r"^[a-zA-Z0-9]+$")]
PhoneNumber = Annotated[str, Field(pattern=r"^\d{10}$")]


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
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ContactCreate(BaseModel):
    name: AlphanumericStr
    email: EmailStr
    title: str
    phone: str


class ContactRead(BaseModel):
    id: int
    name: AlphanumericStr
    email: EmailStr
    title: str
    phone: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class VendorCreate(BaseModel):
    company_name: str
    addresses: List[AddressCreate]
    contacts: List[ContactCreate]


class VendorRead(BaseModel):
    id: int
    company_name: str
    addresses: List[AddressRead]
    contacts: List[ContactRead]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
