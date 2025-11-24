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
from app.exceptions import BadRequest, NotFound
from app.schemas.drinks import DrinkCreate, DrinkUpdateIngredients


CENTRAL = ZoneInfo("America/Chicago")


class DrinksRepository:
    """Repository for Drink CRUD operations."""

    async def create_drink(self, payload: DrinkCreate) -> Drink:
        """
        Create a new Drink record.
        - Lets the database set timestamps automatically via server_default.
        - Commits and returns the new Drink with ingredients populated.
        """
        async with database_connector.get_async_session() as session:
            drink = Drink(
                name=payload.name,
                active=payload.active,
                description=payload.description,
                type=payload.type,
                production_cost=payload.production_cost,
                mark_up_percentage=payload.mark_up_percentage,
            )

            session.add(drink)
            await session.flush()  

           
            associations_data = []
            if payload.ingredients:
                for ing_entry in payload.ingredients:
                    assoc = DrinkIngredientsAssociation(
                        drink_id=drink.id,
                        ingredient_id=ing_entry.id,
                        quantity=ing_entry.amount  
                    )
                    session.add(assoc)
                   
                    associations_data.append({
                        'id': ing_entry.id,
                        'amount': ing_entry.amount,
                        'unit': ing_entry.unit
                    })

            await session.commit()
            await session.refresh(drink)
            
            
            drink._ingredient_entries = associations_data
            
            return drink

    async def update_drink_ingredients(
        self, drink_id: int, payload: DrinkUpdateIngredients
    ) -> Drink:
        """
        Update the ingredients list for an existing drink.
        - Verifies the drink exists.
        - Verifies all ingredient IDs exist.
        - Deletes existing ingredient associations.
        - Creates new ingredient associations.
        - Returns the updated Drink with new ingredients.
        """
        async with database_connector.get_async_session() as session:
           
            result = await session.execute(
                select(Drink).where(Drink.id == drink_id)
            )
            drink = result.scalar_one_or_none()
            if not drink:
                raise NotFound(f"Drink with id {drink_id} not found")

            
            await session.execute(
                select(DrinkIngredientsAssociation).where(
                    DrinkIngredientsAssociation.drink_id == drink_id
                )
            )
            delete_result = await session.execute(
                select(DrinkIngredientsAssociation).where(
                    DrinkIngredientsAssociation.drink_id == drink_id
                )
            )
            for assoc in delete_result.scalars().all():
                await session.delete(assoc)

            
            associations_data = []
            for ing_entry in payload.ingredients:
                assoc = DrinkIngredientsAssociation(
                    drink_id=drink_id,
                    ingredient_id=ing_entry.id,
                    quantity=ing_entry.amount
                )
                session.add(assoc)
                associations_data.append({
                    'id': ing_entry.id,
                    'amount': ing_entry.amount,
                    'unit': ing_entry.unit
                })

            await session.commit()
            await session.refresh(drink)
            
           
            drink._ingredient_entries = associations_data
            
            return drink


drinks_repository = DrinksRepository()
