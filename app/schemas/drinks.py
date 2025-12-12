from typing import Annotated
from pydantic import computed_field, BeforeValidator, Field, BaseModel, model_serializer

from app.models import ingredient

from .base import (
    ItemQuantitySchema,
    ModelCreateSchema,
    ModelReadSchemaWithIDDates,
    ModelUpdateSchema,
)
from .ingredients import (
    IngredientItemCreateSchema,
    IngredientReadSchema,
)
from ..enums import DrinkTypeEnum
from ..validators import (
    name_validator,
    number_validator,
    length_validator,
    regex_validator,
)


class DrinkCreateSchema(ModelCreateSchema):
    name: Annotated[str, BeforeValidator(lambda v: name_validator(v, max_len=100))] = (
        Field()
    )
    description: Annotated[
        str,
        BeforeValidator(
            lambda v: regex_validator(
                v,
                pattern=r"^[\w\s.,!?-]{0,200}$",
                error_msg="Description contains invalid characters or exceeds length limit of 200.",
            )
        ),
    ] = Field()
    ingredients: Annotated[
        list[ItemQuantitySchema],
        BeforeValidator(lambda v: length_validator(v, min_len=1)),
    ] = Field()
    type: DrinkTypeEnum = Field()
    production_cost: Annotated[
        float,
        BeforeValidator(
            lambda v: number_validator(v, precision=2, allow_negative=False)
        ),
    ] = Field()
    mark_up_percentage: Annotated[
        float,
        BeforeValidator(
            lambda v: number_validator(v, precision=2, allow_negative=False)
        ),
    ] = Field()


class DrinkReadSchema(ModelReadSchemaWithIDDates):
    name: str = Field()
    description: str = Field()
    type: DrinkTypeEnum = Field()
    mark_up_percentage: float = Field()
    production_cost: float = Field()
    active: bool = Field()
    ingredients: list[IngredientReadSchema] = Field(exclude=True)
    ingredient_list: list[ItemQuantitySchema] = Field()

    @computed_field(return_type=float)
    @property
    def sale_price(self):
        ingredients_cost = 0
        for idx, ingredient in enumerate(self.ingredients):
            ingredients_cost += (
                ingredient.purchasing_cost * self.ingredient_list[idx].quantity
            )
        pre_sale_cost = self.production_cost + ingredients_cost
        return round(
            pre_sale_cost + (pre_sale_cost * (self.mark_up_percentage / 100)), 2
        )
    
    def model_dump(self, *args, **kwargs) -> dict:
        """Override model_dump to include serialized ingredients."""
        data = super().model_dump(*args, **kwargs)
        return self.serialize_data(data)
    
    @model_serializer(mode="wrap")
    def serialize_drink(self, handler) -> dict:
        return self.serialize_data(handler(self))
    
    def serialize_data(self, data) -> dict:
        ingredient_list = data.pop("ingredient_list", [])
        for idx, ingredient_item in enumerate(ingredient_list):
            ingredient_item['name'] = self.ingredients[idx].name
            ingredient_item['purchasing_cost'] = self.ingredients[idx].purchasing_cost
            ingredient_item['unit_of_measure'] = self.ingredients[idx].unit_of_measure
            ingredient_item['allergens'] = self.ingredients[idx].allergens
        data['ingredients'] = ingredient_list
        return data


class DrinkUpdateSchema(ModelUpdateSchema):
    """Schema for updating the ingredients list of a drink."""

    ingredients: Annotated[
        list[IngredientItemCreateSchema] | None,
        BeforeValidator(lambda v: length_validator(v, min_len=1)),
    ] = Field()
