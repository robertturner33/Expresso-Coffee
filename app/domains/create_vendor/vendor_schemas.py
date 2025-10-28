from pydantic import BaseModel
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

    class Config:
        orm_mode = True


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

    class Config:
        orm_mode = True


class VendorCreate(BaseModel):
    companyname: str
    address: List[AddressCreate]
    contact: List[ContactCreate]


class VendorRead(BaseModel):
    id: int
    companyname: str
    address: List[AddressRead]
    contact: List[ContactRead]

    class Config:
        orm_mode = True
