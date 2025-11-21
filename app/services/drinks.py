from __future__ import annotations
from app.exceptions import BadRequest
from app.schemas.drinks import DrinkCreate, DrinkRead
from app.repositories.drinks import drinks_repository


class DrinksService:
    """
    Service layer for Drink use cases.
    - Validates the incoming payload using DrinkCreate.
    - Delegates DB logic to DrinksRepository.
    - Returns DrinkRead for API responses.
    """

    @staticmethod
    async def create_drink(payload: dict) -> dict:
        dto = DrinkCreate.model_validate(payload)
        if dto.active is None:
            raise BadRequest("active field is required")
        drink_obj = await drinks_repository.create_drink(dto)
        
        # Build response dict manually
        response = {
            'id': drink_obj.id,
            'name': drink_obj.name,
            'active': drink_obj.active,
            'description': drink_obj.description,
            'type': drink_obj.type,
            'production_cost': float(drink_obj.production_cost),
            'mark_up_percentage': float(drink_obj.mark_up_percentage),
            'created_at': drink_obj.created_at,
            'updated_at': drink_obj.updated_at,
            'ingredients': getattr(drink_obj, '_ingredient_entries', []),
        }
        
        # Calculate sale_price
        response['sale_price'] = response['production_cost'] * (1.0 + (response['mark_up_percentage'] / 100.0))
        
        return response


drinks_service = DrinksService()
