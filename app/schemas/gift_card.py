from pydantic import BaseModel, Field
from datetime import date


class Gift_Card_Create(BaseModel):
    code: str
    purchase_date: date
    initial_balance: float = Field(gt=0)
    remaining_balance: float = Field(gt=0)
    active: bool


class Gift_Card_Read(Gift_Card_Create):
    model_config = {"from_attributes": True}
    id: int
    # code: str
    # purchase_date: date
    # initial_balance: float = Field(gt=0)
    # remaining_balance: float = Field(gt=0)
    # active: bool
