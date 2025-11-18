from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime
from typing import Annotated
import re

AlphanumericStr = Annotated[
    str,
    Field(pattern=r"^[a-zA-Z0-9]+$"),
]


class CustomerCreate(BaseModel):
    first_name: AlphanumericStr
    last_name: AlphanumericStr
    email: EmailStr
    phone_number: str
    lifetime_spent: Optional[float] = 0.00

    @field_validator("phone_number")
    def valid_phone(cls, v: str):
        pattern = r"^\d{10}$"
        if not re.fullmatch(pattern, v):
            raise ValueError("Phone number must be 10 digits")
        return v


class CustomerUpdate(BaseModel):
    first_name: Optional[AlphanumericStr] = None
    last_name: Optional[AlphanumericStr] = None
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = None
    active: Optional[bool] = None

    @field_validator("phone_number")
    def valid_phone(cls, v: str):
        if v is not None:
            pattern = r"^\d{10}$"
            if not re.fullmatch(pattern, v):
                raise ValueError("Phone number must be 10 digits")
        return v


class CustomerRead(CustomerCreate):
    id: int
    active: bool = True
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
