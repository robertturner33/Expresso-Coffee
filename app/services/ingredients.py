from sqlalchemy.exc import IntegrityError
from app.repositories.ingredients import ingredients_repository
from app.schemas.ingredients import IngredientCreate
from app.models.ingredient import Ingredient
from app.exceptions import BadRequest

class IngredientService:
    def __init__(self):
        self.repository = ingredients_repository

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        """Create ingredient handling domain/business concerns (validation already done by schema)."""
        try:
            return await self.repository.create(ingredient_data)
        except IntegrityError as e:
            # Translate low-level DB integrity errors to domain BadRequest
            raise BadRequest("Database integrity error: duplicate or invalid ingredient") from e
        except ValueError as e:
            # Re-raise validation errors (already handled by global handlers if needed)
            raise BadRequest(str(e)) from e


ingredient_service = IngredientService()