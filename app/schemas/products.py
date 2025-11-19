"""Module containing all product data objects"""
from typing import Annotated
from pydantic import BeforeValidator, AfterValidator, computed_field
from .base import Field, ModelCreateSchema, ModelReadSchemaWithIDDates
from ..enums import ProductTypeEnum
from ..validators import positive_num_validator,  float_validator, name_validator

class ProductCreateSchema(ModelCreateSchema):    
    name: Annotated[str, AfterValidator(lambda x: name_validator(x, 100))] = Field()
    type: ProductTypeEnum = Field()
    active: bool = Field(default=True)
    purchasing_cost: Annotated[
        float, AfterValidator(lambda x: float_validator(x, allow_negative=False))
    ] = Field()
    vendor_id: Annotated[int | None, BeforeValidator(positive_num_validator)] = Field(default=None)
    purchasing_cost: Annotated[
        float, AfterValidator(lambda x: float_validator(x, allow_negative=False))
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

    @property
    @computed_field
    def sale_price(self):
        return self.purchasing_cost + (self.purchasing_cost * self.markup_percentage)