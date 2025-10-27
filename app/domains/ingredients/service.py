# app/domains/ingredients/service.py
from sqlalchemy.ext.asyncio import AsyncSession
from app.domains.ingredients.repository import IngredientRepository
from app.domains.ingredients.schemas import IngredientCreate
from app.domains.ingredients.models import Ingredient
from typing import List

class IngredientService:
    def __init__(self, db: AsyncSession):
        self.repo = IngredientRepository(db)

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        existing = await self.repo.get_by_name(ingredient_data.name)
        if existing:
            raise ValueError(f"Ingredient '{ingredient_data.name}' already exists.")
        return await self.repo.create(ingredient_data)

    async def list_ingredients(self) -> List[Ingredient]:
        return await self.repo.list_all()

    async def get_ingredient(self, ingredient_id: int) -> Ingredient:
        ingredient = await self.repo.get_by_id(ingredient_id)
        if not ingredient:
            raise ValueError(f"Ingredient with id {ingredient_id} not found.")
        return ingredient
