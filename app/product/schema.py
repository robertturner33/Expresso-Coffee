from __future__ import annotations
from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):
    type: str = Field(min_length=1, max_length=50)
    active: bool = True
    name: str = Field(min_length=1, max_length=100)
    vendor_id: int
    purchasing_cost: float = Field(gt=0)
    mark_up_percentage: float = Field(ge=0)
    allergen_list: str | None = None


class ProductOut(ProductCreate):
    id: int
    sale_price: float
    model_config = ConfigDict(from_attributes=True)
