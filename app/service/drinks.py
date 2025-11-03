from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.drinks import DrinkRepository
from app.schemas.drinks import DrinkCreate, DrinkRead
from app.models.drinks import Drink


class DrinkService:
    def __init__(self, db: AsyncSession):
        self.repository = DrinkRepository(db)

    async def create_drink(self, drink_data: DrinkCreate):
        try:
            db_drink = await self.repository.create(drink_data)
            # validate/convert ORM object into pydantic model (dict) to ensure response matches
            validated = DrinkRead.model_validate(db_drink)
            return validated.model_dump()
        except ValueError as e:
            raise e