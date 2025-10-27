# app/domains/ingredients/repository.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.domains.ingredients.models import Ingredient
from app.domains.ingredients.schemas import IngredientCreate
from typing import List, Optional

class IngredientRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, ingredient_id: int) -> Optional[Ingredient]:
        result = await self.db.execute(select(Ingredient).filter_by(id=ingredient_id))
        return result.scalars().first()

    async def get_by_name(self, name: str) -> Optional[Ingredient]:
        result = await self.db.execute(select(Ingredient).filter_by(name=name))
        return result.scalars().first()


    async def create(self, ingredient: IngredientCreate) -> Ingredient:
        db_ingredient = Ingredient(**ingredient.dict())
        self.db.add(db_ingredient)
        await self.db.commit()
        await self.db.refresh(db_ingredient)
        return db_ingredient

    async def list_all(self) -> List[Ingredient]:
        result = await self.db.execute(select(Ingredient))
        return result.scalars().all()
