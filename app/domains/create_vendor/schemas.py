from pydantic import BaseModel


class VendorCreate(BaseModel):
    companyname: str


class CustomerRead(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True
