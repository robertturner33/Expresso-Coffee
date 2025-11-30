from ..db import database_connector
from ..models.drink import Drink
from ..models.drink import DrinkIngredient



class DrinksRepository:
    """Repository for Drink CRUD operations."""

    _instance: 'DrinksRepository | None' = None
    
    def __new__(cls) -> "DrinksRepository":
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    async def create(cls, **payload) -> Drink:
        """
        Create a new Drink record.
        - Lets the database set timestamps automatically via server_default.
        - Commits and returns the new Drink with ingredients populated.
        """
        async with database_connector.get_async_session() as session:
            ingredient_list: list = payload.pop('ingredients')
            drink = Drink(**payload)
            session.add(drink)
            await session.flush()  
            for drink_ing in ingredient_list:
                _drink_ing = DrinkIngredient(
                    ingredient_id=drink_ing['id'], 
                    drink_id=drink.id, 
                    quantity = drink_ing['quantity']
                )
                session.add(_drink_ing)

            await session.commit()
            await session.refresh(drink)
            return drink

