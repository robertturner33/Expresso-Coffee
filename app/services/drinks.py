from __future__ import annotations
from app.repositories.drinks import drinks_repository
from app.repositories.ingredients import ingredients_repository
from app.schemas.drinks import DrinkCreate, DrinkRead, DrinkUpdateIngredients
from app.exceptions import BadRequest


class DrinksService:
    """Service layer for Drink use cases."""

    async def create(self, payload: DrinkCreate) -> DrinkRead:
        """Create a new drink."""
        if payload.ingredients:
            ingredient_ids = [ing.id for ing in payload.ingredients]
            await self._verify_ingredient_ids(ingredient_ids)
        
        # Map 'ingredients' to 'ingredient_list' for the repository
        drink_data = payload.model_dump()
        drink_data['ingredient_list'] = drink_data.pop('ingredients', [])
        
        drink = await drinks_repository.create(**drink_data)
        return DrinkRead.model_validate(drink)

    async def update_drink_ingredients(self, drink_id: int, payload: DrinkUpdateIngredients) -> DrinkRead:
        """Update the ingredients list for an existing drink."""
        if payload.ingredients:
            ingredient_ids = [ing.id for ing in payload.ingredients]
            await self._verify_ingredient_ids(ingredient_ids)
        
        drink = await drinks_repository.update_drink_ingredients(drink_id, payload)
        return DrinkRead.model_validate(drink)

    @staticmethod
    async def _verify_ingredient_ids(ingredient_ids: list[int]) -> None:
        """Ensure all ingredient IDs exist, otherwise raise BadRequest."""
        if not ingredient_ids:
            return
        
        existing_ids = await ingredients_repository.get_existing_ingredient_ids(ingredient_ids)
        missing = set(ingredient_ids) - existing_ids
        if missing:
            raise BadRequest(f"Invalid ingredient IDs: {sorted(missing)}")


drinks_service = DrinksService()
