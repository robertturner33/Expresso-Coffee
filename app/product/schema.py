from typing import List, Optional
from pydantic import BaseModel, Field, computed_field


class ProductBase(BaseModel):
    type: str = Field(..., min_length=1, max_length=64)
    name: str = Field(..., min_length=1, max_length=64)
    active: bool = True
    vendor_id: Optional [int] = None
    purchase_cost: float = Field(..., gt=0)
    markup_percentage: float = Field(..., ge=0, le= 100)
    allergen_list: Optional[List[str]] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    type: Optional[str] = Field(..., min_length=1, max_length=64)
    name: Optional[str] = Field(..., min_length=1, max_length=64)
    active: Optional[bool] = True
    vendor_id: Optional[int] = Field(..., ge=1)
    purchase_cost: Optional[float] = Field(..., gt=0)
    markup_percentage: Optional[float] = Field(..., ge=0, le= 100)
    allergen_list: Optional[List[str]] = None

class ProductView(BaseModel):
    id: int
    type: str
    name: str
    active: bool
    vendor_id: Optional [int] = None
    purchase_cost: float
    markup_percentage: float
    allergen_list: Optional[List[str]]
    

    @computed_field
    @property
    def sale_price(self) -> float:
        return round(self.purchase_cost + (self.purchase_cost * self.markup_percentage / 100.0), 2)

    model_config = dict(from_attributes=True)
