from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.ingredients import IngredientRepository
from app.schemas.ingredients import IngredientCreate
from app.models.ingredients import Ingredient

class IngredientService:
    def __init__(self, db: AsyncSession):
        self.repository = IngredientRepository(db)

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        # ⚠️ We are REMOVING the explicit 'if await self.repository.get_by_name(...):' check here
        # and relying on the repository to handle the duplicate check via DB constraint
        # (which raises IntegrityError -> ValueError).
        
        try:
            db_ingredient = await self.repository.create(ingredient_data)
            return db_ingredient
        except ValueError as e:
            # Catch the ValueError raised by the repository upon IntegrityError (duplicate)
            # and re-raise it, allowing the router to catch it and convert to HTTP 400.
            raise e