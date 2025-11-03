from sqlalchemy.ext.asyncio import AsyncSession
from app.repository.drinks import DrinkRepository
from app.schemas.drinks import DrinkCreate, DrinkRead



class DrinkService:
    def __init__(self, db: AsyncSession):
        self.repository = DrinkRepository(db)

    async def create_drink(self, drink_data: DrinkCreate):
        try:
            db_drink = await self.repository.create(drink_data)
           
            validated = DrinkRead.model_validate(db_drink)
            return validated.model_dump()
        except ValueError as e:
            raise e