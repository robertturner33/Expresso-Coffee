from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.domains.drinks.models import Drink
from app.domains.drinks.schemas import DrinkCreate

class DrinkRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_name(self, name: str):
        result = await self.db.execute(select(Drink).filter_by(name=name))
        return result.scalars().first()

    async def create(self, drink: DrinkCreate) -> Drink:
        db_drink = Drink(**drink.dict())
        self.db.add(db_drink)
        await self.db.commit()
        await self.db.refresh(db_drink)
        return db_drink

    async def list_all(self):
        result = await self.db.execute(select(Drink))
        return result.scalars().all()
