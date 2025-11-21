from __future__ import annotations
from datetime import datetime
from zoneinfo import ZoneInfo
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from app.db import database_connector
from app.models.ingredient import Ingredient
from app.models.drink import Drink
from app.models.drink_ingredient import DrinkIngredientsAssociation
from app.schemas.ingredients import IngredientCreate
from app.exceptions import BadRequest


CENTRAL = ZoneInfo("America/Chicago")


class IngredientRepository:
    """Repository for Ingredient CRUD operations."""

    async def create(self, ingredient: IngredientCreate) -> Ingredient:
        """
        Create a new Ingredient record.
        - Lets the database set timestamps automatically via server_default.
        - Commits and returns the new Ingredient.
        """
        # Use asynchronous session factory provided by DatabaseConnector
        async with database_connector.get_async_session() as session:
            db_ingredient = Ingredient(
                name=ingredient.name,
                active=ingredient.active,
                purchasing_cost=float(ingredient.purchasing_cost),
                unit_amount=float(ingredient.unit_amount),
                unit_of_measure=ingredient.unit_of_measure,
                allergens=ingredient.allergens,
            )
            
            session.add(db_ingredient)
            
            try:
                await session.commit()
                await session.refresh(db_ingredient)
                return db_ingredient
            except IntegrityError as e:
                await session.rollback()
                raise BadRequest(f"Database integrity error: {str(e)}")


ingredients_repository = IngredientRepository()