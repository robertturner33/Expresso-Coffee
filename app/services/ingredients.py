from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.ingredients import ingredients_repository
from app.schemas.ingredients import IngredientCreate
from app.models.ingredient import Ingredient

class IngredientService:
    def __init__(self):
        self.repository = ingredients_repository

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        try:
            return await self.repository.create(ingredient_data)
        except ValueError as e:
            raise e


ingredient_service = IngredientService()