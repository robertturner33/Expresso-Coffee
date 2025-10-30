
from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.ingredients import IngredientRepository
from app.schemas.ingredients import IngredientCreate
from ..models.ingredients import Ingredient
from typing import List

class IngredientService:
    def __init__(self, db: AsyncSession):
        self.repo = IngredientRepository(db)

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        existing = await self.repo.get_by_name(ingredient_data.name)
        if existing:
            raise ValueError(f"Ingredient '{ingredient_data.name}' already exists.")
        return await self.repo.create(ingredient_data)

   
    
