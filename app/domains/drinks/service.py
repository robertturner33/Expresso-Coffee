from sqlalchemy.ext.asyncio import AsyncSession
from app.domains.drinks.repository import DrinkRepository
from app.domains.drinks.schemas import DrinkCreate
from app.domains.drinks.models import Drink
from typing import List

class DrinkService:
    def __init__(self, db: AsyncSession):
        self.repo = DrinkRepository(db)

    async def create_drink(self, drink_data: DrinkCreate) -> Drink:
        existing = await self.repo.get_by_name(drink_data.name)
        if existing:
            raise ValueError(f"Drink '{drink_data.name}' already exists.")
        return await self.repo.create(drink_data)

    async def list_drinks(self) -> List[Drink]:
        return await self.repo.list_all()
