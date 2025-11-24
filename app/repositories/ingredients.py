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
        """Persist a new Ingredient and return it. (No business logic)."""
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
            await session.commit()
            await session.refresh(db_ingredient)
            return db_ingredient

    async def get_existing_ingredient_ids(self, ingredient_ids: list[int]) -> set[int]:
        """Return a set of ingredient IDs that currently exist in the database."""
        if not ingredient_ids:
            return set()
        async with database_connector.get_async_session() as session:
            result = await session.execute(
                select(Ingredient.id).where(Ingredient.id.in_(ingredient_ids))
            )
            return {row[0] for row in result.all()}


ingredients_repository = IngredientRepository()