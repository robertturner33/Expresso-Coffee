from typing import Annotated
from pydantic import computed_field, BeforeValidator, Field
from pytest import mark

from app.routers import ingredients
from .base import ModelCreateSchema, ModelReadSchemaWithID, ModelReadSchemaWithIDDates, ModelUpdateSchema
from .ingredients import IngredientItemCreateSchema, IngredientItemReadSchema
from ..enums import DrinkTypeEnum
from ..validators import name_validator, number_validator, length_validator, regex_validator


class DrinkReadBaseSchema(ModelReadSchemaWithID):
    name: str = Field()
    ingredients: list[IngredientItemReadSchema] = Field()
    mark_up_percentage: float = Field()
    production_cost: float = Field()

    @computed_field(return_type=float)
    @property
    def sale_price(self):
        ingredients_cost = sum([i.get_sale_price() for i in self.ingredients])
        pre_sale_cost = self.production_cost + ingredients_cost
        return round(pre_sale_cost + (pre_sale_cost * (self.mark_up_percentage / 100)), 2)
class DrinkCreateSchema(ModelCreateSchema):
    name: Annotated[str, BeforeValidator(lambda v: name_validator(v, max_len=100))] = Field()
    description: Annotated[
        str, 
        BeforeValidator(lambda v: regex_validator(
            v, 
            pattern=r'^[\w\s.,!?-]{0,200}$', 
            error_msg="Description contains invalid characters or exceeds length limit of 200."
    ))] = Field()
    ingredients: Annotated[list[IngredientItemCreateSchema], BeforeValidator(lambda v: length_validator(v, min_len=1))] = Field()
    type: DrinkTypeEnum = Field()
    production_cost: Annotated[
        float, 
        BeforeValidator(lambda v: number_validator(v, precision=2, allow_negative=False))
    ] = Field()
    mark_up_percentage: Annotated[
        float, 
        BeforeValidator(lambda v: number_validator(v, precision=2, allow_negative=False))
    ] = Field()



class DrinkReadSchema(ModelReadSchemaWithIDDates):
    name: str= Field()
    description: str = Field()
    ingredients:  list[IngredientItemReadSchema] = Field()
    type: DrinkTypeEnum = Field()
    production_cost: float = Field()
    mark_up_percentage: float = Field()
    active: bool = Field()

    @computed_field
    @property
    def sale_price(self) -> float:
        ingredients_cost = sum([i.get_sale_price() for i in self.ingredients])
        pre_sale_cost = self.production_cost + ingredients_cost
        return pre_sale_cost + (pre_sale_cost * (self.mark_up_percentage / 100))

class DrinkUpdateSchema(ModelUpdateSchema):
    """Schema for updating the ingredients list of a drink."""
    ingredients: Annotated[
        list[IngredientItemCreateSchema] | None, 
        BeforeValidator(lambda v: length_validator(v, min_len=1))
    ] = Field()

class DrinkItemCreateSchema(ModelCreateSchema):
    drink_id: Annotated[int, BeforeValidator(lambda x: number_validator(x, allow_negative=False))]
    quantity: Annotated[int, BeforeValidator(lambda x: number_validator(x, allow_negative=False))]
    
class DrinkItemReadSchema(DrinkReadBaseSchema):
    quantity: int = Field()

