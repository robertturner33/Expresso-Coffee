from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from ..models.drinks import Drink
from ..schemas.drinks import DrinkCreate
import json


class DrinkRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, drink: DrinkCreate) -> Drink:
        # prepare payload dict and compute sale_price
        payload = drink.model_dump()

        prod_cost = payload.get("production_cost")
        markup = payload.get("mark_up_percentage")
        if prod_cost is not None and markup is not None:
            sale_price = prod_cost + (prod_cost * (markup / 100))
            payload["sale_price"] = sale_price

        # convert ingredients list to JSON string for DB storage
        ingredients = payload.get("ingredients")
        if ingredients is not None:
            payload["ingredients"] = json.dumps(ingredients)

        db_drink = Drink(**payload)
        self.db.add(db_drink)

        try:
            await self.db.commit()
            await self.db.refresh(db_drink)
            return db_drink
        except IntegrityError as e:
            await self.db.rollback()
            raise ValueError(f"Database integrity error: {e}")
