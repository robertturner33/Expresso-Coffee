from ..models.gift_card import GiftCard
from app.db import database_connector


class GiftCardRepository:
    async def create(self, **create_data) -> GiftCard:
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
        async with database_connector.get_session() as session:
            gift_card = await session.get(GiftCard, id)
            for key, value in update_data.items():
                setattr(gift_card, key, value)
            session.add(gift_card)
            await session.commit()
            await session.refresh(gift_card)
            return gift_card


gift_card_repository = GiftCardRepository()
update_gift_card = gift_card_repository.update
