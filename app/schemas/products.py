"""Module containing all product data objects"""
from typing import Annotated
from pydantic import BeforeValidator, AfterValidator, computed_field
from .base import Field, ModelCreateSchema, ModelReadSchemaWithIDDates
from ..enums import ProductTypeEnum
from ..validators import positive_num_validator, float_validator, name_validator

class ProductCreateSchema(ModelCreateSchema):    
    name: Annotated[str, AfterValidator(lambda x: name_validator(x, 100))] = Field()
    type: ProductTypeEnum = Field()
    purchasing_cost: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ] = Field()
    vendor_id: Annotated[int, BeforeValidator(positive_num_validator)] = Field()
    purchasing_cost: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ] = Field()
    allergen_list: list[str] = Field(default_factory=list)
    markup_percentage: Annotated[
        float, BeforeValidator(lambda x: float_validator(x, allow_negative=False))
    ] = Field()

    
class ProductReadSchema(ModelReadSchemaWithIDDates):
    name: str = Field()
    type: ProductTypeEnum = Field()
    active: bool = Field()
    purchasing_cost: float = Field()
    vendor_id: int = Field()
    purchasing_cost: float = Field()
    allergen_list: list[str] = Field(default_factory=list)
    markup_percentage: float = Field()

    @computed_field(return_type=float)
    @property

    def sale_price(self) -> float:
        return round(self.purchasing_cost + (self.purchasing_cost * (self.markup_percentage / 100)), 2)
    

    def get_view_for_purchase(self):
        return {
            'name': self.name,
            'sale_price': self.sale_price
        }