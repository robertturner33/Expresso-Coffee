from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from ..models.drinks import Drink
from ..schemas.drinks import DrinkCreate

class DrinkRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, drink: DrinkCreate) -> Drink:
        db_drink = Drink(**drink.model_dump())
        self.db.add(db_drink)

        try:
            await self.db.commit()
            await self.db.refresh(db_drink)
            return db_drink
        except IntegrityError as e:
            await self.db.rollback()
            raise ValueError(f"Database integrity error: {e}")
