from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.ingredients import IngredientRepository
from app.schemas.ingredients import IngredientCreate
from app.models.ingredients import Ingredient

class IngredientService:
    def __init__(self, db: AsyncSession):
        self.repository = IngredientRepository(db)

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        # ✅ CLEANER LOGIC: Explicitly check for duplicate before calling create.
        existing_ingredient = await self.repository.get_by_name(ingredient_data.name)
        if existing_ingredient:
            # Raise the ValueError that the router is configured to catch and convert to 400.
            raise ValueError(f"Ingredient with name '{ingredient_data.name}' already exists.")
        
        # Call the repository, which will handle persistence and DB integrity errors.
        try:
            db_ingredient = await self.repository.create(ingredient_data)
            return db_ingredient
        except ValueError as e:
            # Re-raise any ValueError (from the repository's IntegrityError catch)
            # This is a safety net if the pre-check somehow failed.
            raise e