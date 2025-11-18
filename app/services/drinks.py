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
    async def create_drink(payload: dict) -> DrinkRead:
        dto = DrinkCreate.model_validate(payload)
        if dto.active is None:
            raise BadRequest("active field is required")
        drink_obj = await drinks_repository.create_drink(dto)
        return DrinkRead.model_validate(drink_obj, from_attributes=True)


drinks_service = DrinksService()
