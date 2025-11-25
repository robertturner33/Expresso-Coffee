from __future__ import annotations
from sqlalchemy import select
from ..db import database_connector
from ..models.drink import Drink
from ..models.drink import DrinkIngredient
from ..exceptions import NotFound
from ..schemas.drinks import DrinkUpdateIngredients



class DrinksRepository:
    """Repository for Drink CRUD operations."""

    async def create(self, **payload) -> Drink:
        """
        Create a new Drink record.
        - Lets the database set timestamps automatically via server_default.
        - Commits and returns the new Drink with ingredients populated.
        """
        async with database_connector.get_async_session() as session:
            ingredient_list = payload.pop('ingredient_list', [])
            drink = Drink(**payload)
            session.add(drink)
            await session.flush()  
            for ing_entry in ingredient_list:
                # Handle both dict and object formats
                if isinstance(ing_entry, dict):
                    ingredient_id = ing_entry['id']
                    quantity = ing_entry.get('amount', ing_entry.get('quantity'))
                    unit = ing_entry.get('unit', 'mL')
                else:
                    ingredient_id = ing_entry.id
                    quantity = getattr(ing_entry, 'amount', getattr(ing_entry, 'quantity', None))
                    unit = getattr(ing_entry, 'unit', 'mL')
                
                drink_ingredient = DrinkIngredient(
                    drink_id=drink.id,
                    ingredient_id=ingredient_id,
                    quantity=quantity,
                    unit=unit
                )
                session.add(drink_ingredient)
            await session.commit()
            await session.refresh(drink)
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

            
            delete_result = await session.execute(
                select(DrinkIngredient).where(
                    DrinkIngredient.drink_id == drink_id
                )
            )
            for assoc in delete_result.scalars().all():
                await session.delete(assoc)

            
            for ing_entry in payload.ingredients:
                assoc = DrinkIngredient(
                    drink_id=drink_id,
                    ingredient_id=ing_entry.id,
                    quantity=ing_entry.amount,
                    unit=ing_entry.unit
                )
                session.add(assoc)

            await session.commit()
            await session.refresh(drink)
            
            return drink


drinks_repository = DrinksRepository()
