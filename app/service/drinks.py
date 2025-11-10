from __future__ import annotations
from app.schemas.drinks import DrinkCreate, DrinkRead
from app.repository.drinks import drinks_repository



class DrinksService:
    """
    Service for Drink use cases.

    - Validates incoming payload using DrinkCreate.model_validate()
    - Calls repository for business validation + DB insert
    - Returns DrinkRead for output response
    """

    @staticmethod
    async def create_drink(payload: dict) -> DrinkRead:
        dto = DrinkCreate.model_validate(payload)
        obj = await drinks_repository.create_drink(dto.model_dump())
        return DrinkRead.model_validate(obj, from_attributes=True)

drinks_service = DrinksService()