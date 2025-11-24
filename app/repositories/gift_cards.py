from ..models.gift_card import GiftCard
from app.db import database_connector
from sqlalchemy import update, select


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
        """
        async with database_connector.get_async_session() as session:
            new_gift_card = GiftCard(**create_data)
            session.add(new_gift_card)
            await session.commit()
            await session.refresh(new_gift_card)
            return new_gift_card

    async def update(self, id_or_giftcard: int | GiftCard, **update_data: dict) -> GiftCard | None:
        """Update an existing GiftCard record in the database.
        Args:
            id_or_giftcard (int | GiftCard): The ID of the gift card to update
                or the GiftCard ORM object itself.
            **update_data: Keyword arguments matching the `GiftCard`
                model fields to be updated.
        Returns:
            GiftCard: The updated GiftCard ORM object.
        """
        async with database_connector.get_async_session() as session:
            if isinstance(id_or_giftcard, int):
                gift_card = (
                    await session.execute(
                        select(GiftCard).where(GiftCard.id == id_or_giftcard)
                    )
                ).scalar_one_or_none()
                if gift_card is None:
                    return None
            else:
                gift_card = id_or_giftcard
            
            for key, value in update_data.items():
                setattr(gift_card, key, value)
            session.add(gift_card)
            await session.commit()
            await session.refresh(gift_card)
            return gift_card


gift_card_repository = GiftCardRepository()
