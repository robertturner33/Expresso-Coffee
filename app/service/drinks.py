from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.drinks import DrinkRepository
from app.schemas.drinks import DrinkCreate
from app.models.drinks import Drink


class DrinkService:
    def __init__(self, db: AsyncSession):
        self.repository = DrinkRepository(db)

    async def create_drink(self, drink_data: DrinkCreate) -> Drink:
        try:
            return await self.repository.create(drink_data)
        except ValueError as e:
            raise e