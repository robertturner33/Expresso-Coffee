from sqlalchemy.exc import IntegrityError
from ..repositories.ingredients import ingredients_repository
from ..schemas.ingredients import IngredientCreate
from ..models.ingredient import Ingredient
from ..exceptions import BadRequest

class IngredientService:
    def __init__(self):
        self.repository = ingredients_repository

    async def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        """Create ingredient handling domain/business concerns (validation already done by schema)."""
        try:
            return await self.repository.create(ingredient_data)
        except IntegrityError as e:
            
            raise BadRequest("Database integrity error: duplicate or invalid ingredient") from e
        except ValueError as e:
            
            raise BadRequest(str(e)) from e


ingredient_service = IngredientService()