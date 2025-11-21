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
        async with database_connector.get_async_session() as session:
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

            # Store ingredient associations with amount/unit
            associations_data = []
            if payload.ingredients:
                for ing_entry in payload.ingredients:
                    assoc = DrinkIngredientsAssociation(
                        drink_id=drink.id,
                        ingredient_id=ing_entry.id,
                        quantity=ing_entry.amount  # Store amount as quantity
                    )
                    session.add(assoc)
                    # Keep track of the data for response
                    associations_data.append({
                        'id': ing_entry.id,
                        'amount': ing_entry.amount,
                        'unit': ing_entry.unit
                    })

            await session.commit()
            await session.refresh(drink)
            
            # Attach association data to drink for serialization
            drink._ingredient_entries = associations_data
            
            return drink

    async def _verify_ingredient_ids(
        self, session: AsyncSession, payload: DrinkCreate
    ) -> None:
        """Ensure all ingredient IDs exist, otherwise raise BadRequest."""
        if not payload.ingredients:
            return

        ids = [ing.id for ing in payload.ingredients]
        result = await session.execute(
            select(Ingredient.id).where(Ingredient.id.in_(ids))
        )
        existing = {row[0] for row in result.all()}
        missing = set(ids) - existing
        if missing:
            raise BadRequest(f"Invalid ingredient IDs: {sorted(missing)}")


drinks_repository = DrinksRepository()
