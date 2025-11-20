from __future__ import annotations
from datetime import datetime
from zoneinfo import ZoneInfo
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import database_connector
from app.models.drink import Drink
from app.models.drink_ingredient import DrinkIngredientsAssociation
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
        - Lets the database set timestamps automatically via server_default.
        - Commits and returns the new Drink with ingredients populated.
        """
        async with database_connector.get_session() as session:
            await self._verify_ingredient_ids(session, payload)

            drink = Drink(
                name=payload.name,
                active=payload.active,
                description=payload.description,
                type=payload.type,
                production_cost=payload.production_cost,
                mark_up_percentage=payload.mark_up_percentage,
            )

            session.add(drink)
            await session.flush()  # Get drink.id before creating associations

            if payload.ingredients:
                # Load ingredient objects for the many-to-many relationship
                ingredient_ids = [ing.id for ing in payload.ingredients]
                result = await session.execute(
                    select(Ingredient).where(Ingredient.id.in_(ingredient_ids))
                )
                ingredients_map = {i.id: i for i in result.scalars().all()}
                
                # Assign ingredients via the many-to-many relationship
                drink.ingredients = [ingredients_map[ing.id] for ing in payload.ingredients]

            await session.commit()
            
            # Reload the drink with ingredients eagerly loaded
            result = await session.execute(
                select(Drink)
                .options(selectinload(Drink.ingredients))
                .where(Drink.id == drink.id)
            )
            drink = result.scalar_one()
            
            # Force load ingredients into memory before session closes
            _ = [ing.id for ing in drink.ingredients]
            
            # Make the objects independent of the session
            session.expunge_all()
            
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
