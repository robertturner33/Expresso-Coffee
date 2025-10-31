from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from ..models.ingredients import Ingredient
from ..schemas.ingredients import IngredientCreate

class IngredientRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, ingredient: IngredientCreate) -> Ingredient:
        db_ingredient = Ingredient(**ingredient.model_dump())
        self.db.add(db_ingredient)
        
        try:
            await self.db.commit()
            await self.db.refresh(db_ingredient)
            return db_ingredient
        except IntegrityError as e:
            await self.db.rollback()
            raise ValueError(f"Database integrity error: {e}")