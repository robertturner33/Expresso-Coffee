from pydantic import BaseModel, ConfigDict, EmailStr
from typing import Optional
from datetime import datetime


class CustomerCreate(BaseModel):
    active: bool
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str
    lifetime_spent: Optional[float] = 0.00


class CustomerRead(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str
    lifetime_spent: float
    created_at: Optional[datetime] = None
    upated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
