from pydantic import BaseModel


class CustomerCreate(BaseModel):
    name: str


class CustomerRead(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True
