from __future__ import annotations
from ..repositories.drinks import DrinksRepository
from .ingredients import IngredientService, IngredientReadSchema
from ..schemas.drinks import DrinkCreateSchema, DrinkReadSchema


class DrinksService:
    """Service layer for Drink use cases."""
    _instance: 'DrinksService | None' = None
    
    def __new__(cls) -> "DrinksService":
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    async def create(cls, create_data: DrinkCreateSchema) -> DrinkReadSchema:
        """Create a new drink."""
        drink = await DrinksRepository.create(**create_data.model_dump())
        ingredients = [IngredientReadSchema.model_validate(i) for i in drink.ingredients]
        ingredient_item_list = IngredientService.normalize_items(create_data.ingredients, ingredients)
        return DrinkReadSchema.model_validate({**drink.__dict__, "ingredients": ingredient_item_list})
