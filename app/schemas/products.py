from __future__ import annotations
from pydantic import Field, computed_field, Json, JsonValue
from .base import ModelCreateSchema, ModelReadSchemaWithID


class ProductCreate(ModelCreateSchema):
    type: str = Field(min_length=1, max_length=50)
    active: bool = True
    name: str = Field(min_length=1, max_length=100)
    vendor_id: int
    purchasing_cost: float = Field(gt=0)
    mark_up_percentage: float = Field(ge=0)
    allergen_list: list[str] = Field(default_factory=list)


class ProductRead(ModelReadSchemaWithID):
    type: str = Field(min_length=1, max_length=50)
    active: bool = True
    name: str = Field(min_length=1, max_length=100)
    vendor_id: int
    purchasing_cost: float = Field(gt=0)
    mark_up_percentage: float = Field(ge=0)
    allergen_list: JsonValue = Field(default_factory=list)

    @computed_field
    @property
    def sale_price(self) -> float: 
        return self.purchasing_cost + (self.purchasing_cost * (self.mark_up_percentage / 100))

