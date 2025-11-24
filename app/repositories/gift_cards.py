from ..models.gift_card import GiftCard
from app.db import database_connector
from sqlalchemy import update


class GiftCardRepository:
    async def create(self, **create_data) -> GiftCard:
        """Create a new GiftCard record in the database.

        Args:
            **create_data: Keyword arguments matching the `GiftCard`
                model fields (for example: code, purchase_date, initial_balance,
                remaining_balance, active).

        Returns:
            GiftCard: The persisted ORM object with DB-populated fields
                available (id, created_at, updated_at, etc.).

        Raises:
            Any database/ORM exceptions raised during add/commit/refresh
            (e.g. IntegrityError). These are intentionally not swallowed
            here so that service or router layers can convert them into
            meaningful errors for API clients.
        """
        async with database_connector.get_async_session() as session:
            new_gift_card = GiftCard(**create_data)
            session.add(new_gift_card)
            await session.commit()
            await session.refresh(new_gift_card)
            return new_gift_card

    async def update(self, id: int, **update_data) -> GiftCard:
        """Update an existing GiftCard record in the database.

        Args:
            id (int): The ID of the GiftCard to update.
            **update_data: keyword arguments matching the `GiftCard`
                model fields to be updated.

        Returns:
            GiftCard: the updated ORM object with DB-populated fields
            available (id, created_at, updated_at, etc.).

        Raises:
            Any database/ORM exceptions raised during add/commit/refresh
            (e.g. IntegrityError). These are intentionally not swallowed
            here so that service or router layers can convert them into
            meaningful errors for API clients.
        """
        async with database_connector.get_async_session() as session:
            query = (
                update(GiftCard)
                .where(GiftCard.id == id)
                .values(**update_data)
                .returning(GiftCard)
            )
            result = await session.execute(query)
            await session.commit()
            return result.scalar_one()


gift_card_repository = GiftCardRepository()
