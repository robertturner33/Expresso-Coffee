from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.ingredients import IngredientRepository
from app.schemas.ingredients import IngredientCreate
from app.models.ingredients import Ingredient

class IngredientService:
    def __init__(self, db: AsyncSession):
        self.repository = IngredientRepository(db)

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        try:
            return await self.repository.create(ingredient_data)
        except ValueError as e:
            raise e