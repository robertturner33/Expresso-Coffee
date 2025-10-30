from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.exc import IntegrityError # Import for potential DB errors
from typing import List, Optional

from app.models.ingredients import Ingredient
from app.schemas.ingredients import IngredientCreate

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
        db_ingredient = Ingredient(**ingredient.model_dump())
        self.db.add(db_ingredient)
        
        # 💡 Key Change: Rely on the database's unique constraint to enforce uniqueness.
        try:
            await self.db.commit()
            await self.db.refresh(db_ingredient)
            return db_ingredient
        except IntegrityError as e:
            # If the name is a duplicate, the DB raises IntegrityError.
            # Rollback the session so it can be used again.
            await self.db.rollback()
            
            # Re-raise as a ValueError that the Service Layer can cleanly catch
            # and translate to an HTTP 400.
            # Note: Checking for the specific column name 'ingredients_name_key' 
            # might make this cleaner, but re-raising the exception is safer.
            raise ValueError(f"Database integrity error: {e}") 

    async def list_all(self, limit: int = 100, offset: int = 0) -> List[Ingredient]:
        result = await self.db.execute(
            select(Ingredient).offset(offset).limit(limit)
        )
        return result.scalars().all()