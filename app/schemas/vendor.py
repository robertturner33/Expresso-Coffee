from pydantic import BaseModel, ConfigDict
from typing import Optional, List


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
    name: str
    email: str
    title: str
    phone: str


class ContactRead(BaseModel):
    id: int
    name: str
    email: str
    title: str
    phone: str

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

    model_config = ConfigDict(from_attributes=True)
