from ..db import database_connector
from ..models.ingredient import Ingredient



class IngredientRepository:
    """Repository for Ingredient CRUD operations."""
    _instance: 'IngredientRepository | None' = None

    def __new__(cls) -> "IngredientRepository":
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    async def create(cls, **create_data: dict) -> Ingredient:
        """Persist a new Ingredient and return it. (No business logic)."""
        async with database_connector.get_async_session() as session:
            ingredient =  Ingredient(**create_data)
            session.add(ingredient)
            await session.commit()
            await session.refresh(ingredient)
            return ingredient
        