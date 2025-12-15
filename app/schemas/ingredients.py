from typing import Annotated

from pydantic import Field, BeforeValidator
from ..schemas.base import ModelCreateSchema, ModelReadSchemaWithDates, ModelReadSchemaWithID
from ..enums import IngredientUnitEnum
from ..validators import name_validator, number_validator
    
class IngredientReadBase(ModelReadSchemaWithID):
    name: str = Field()
    purchasing_cost: float = Field()
    unit_amount: float = Field()
    unit_of_measure: IngredientUnitEnum =  Field()
    allergens: list[str] = Field(default=[])

class IngredientCreate(ModelCreateSchema):
    name: Annotated[str, BeforeValidator(lambda v: name_validator(v, max_len=100))] = Field()
    purchasing_cost: Annotated[float, BeforeValidator(lambda v: number_validator(v, precision=2, allow_negative=False))] = Field()
    unit_amount: Annotated[float, BeforeValidator(lambda v: number_validator(v, precision=2, allow_negative=False))] = Field()
    unit_of_measure: IngredientUnitEnum =  Field()
    allergens: list[str] = Field(default=[])



class IngredientReadSchema(IngredientReadBase, ModelReadSchemaWithDates ):
    name: str = Field()
    purchasing_cost: float = Field()
    unit_amount: float = Field()
    unit_of_measure: IngredientUnitEnum =  Field()
    allergens: list[str] = Field(default=[])
    active: bool = Field()


class IngredientItemCreateSchema(ModelCreateSchema):
    id: Annotated[int, BeforeValidator(lambda v: number_validator(v, allow_negative=False))] 
    quantity: Annotated[int, BeforeValidator(lambda v: number_validator(v, allow_negative=False))] 


class IngredientItemReadSchema(IngredientReadBase):
    id: int = Field()
    quantity: Annotated[float, BeforeValidator(lambda v: number_validator(v, allow_negative=False, precision=2))] 

    def get_sale_price(self):
        return self.purchasing_cost * self.quantity
