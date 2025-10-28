from pydantic import BaseModel


class CustomerCreate(BaseModel):
    active: bool
    firstname: str
    lastname: str
    email: str
    lifetime_spent: float


class CustomerRead(BaseModel):
    id: int
    firstname: str
    lastname: str
    email: str
    lifetime_spent: float

    model_config = dict(from_attributes=True)
