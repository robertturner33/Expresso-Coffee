from pydantic import BaseModel, ConfigDict, EmailStr, Field
from typing import Optional
from datetime import datetime
from typing import Annotated

AlphanumericStr = Annotated[str, Field(pattern=r"^[a-zA-Z0-9]+$")]
PhoneNumber = Annotated[str, Field(pattern=r"^\d{10}$")]


class CustomerCreate(BaseModel):
    active: bool = True
    first_name: AlphanumericStr
    last_name: AlphanumericStr
    email: EmailStr
    phone_number: PhoneNumber
    lifetime_spent: Optional[float] = 0.00


class CustomerRead(BaseModel):
    id: int
    first_name: AlphanumericStr
    last_name: AlphanumericStr
    email: EmailStr
    phone_number: PhoneNumber
    lifetime_spent: float
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
