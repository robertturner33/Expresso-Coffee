from __future__ import annotations
from datetime import datetime
from zoneinfo import ZoneInfo
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import database_connector
from app.models.drink import Drink
from app.models.drink_ingredient import DrinkIngredient
from app.models.ingredient import Ingredient
from app.exceptions import BadRequest
from app.schemas.drinks import DrinkCreate


CENTRAL = ZoneInfo("America/Chicago")


class DrinksRepository:
    """Repository for Drink CRUD operations."""

    async def create_drink(self, payload: DrinkCreate) -> Drink:
        """
        Create a new Drink record.
        - Verifies all ingredient IDs exist.
        - Applies timestamps (Central Time).
        - Commits and returns the new Drink.
        """
        async with database_connector.get_session() as session:
            await self._verify_ingredient_ids(session, payload)

            now_central = datetime.now(CENTRAL)

            drink = Drink(
                name=payload.name,
                active=payload.active,
                description=payload.description,
                type=payload.type,
                production_cost=payload.production_cost,
                mark_up_percentage=payload.mark_up_percentage,
                created_at=now_central,
                updated_at=now_central,
            )
            if payload.ingredients:
                drink.drink_ingredients = [
                    DrinkIngredient(
                        ingredient_id=ing.id,
                        amount=ing.amount,
                        unit=ing.unit,
                    )
                for ing in payload.ingredients]

            session.add(drink)
            await session.commit()
            await session.refresh(drink)
            return drink

    async def _verify_ingredient_ids(self, session: AsyncSession, payload: DrinkCreate) -> None:
        """Ensure all ingredient IDs exist, otherwise raise BadRequest."""
        if not payload.ingredients:
            return

        ids = [ing.id for ing in payload.ingredients]
        result = await session.execute(select(Ingredient.id).where(Ingredient.id.in_(ids)))
        existing = {row[0] for row in result.all()}
        missing = set(ids) - existing
        if missing:
            raise BadRequest(f"Invalid ingredient IDs: {sorted(missing)}")


drinks_repository = DrinksRepository()
