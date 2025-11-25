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

    async def read(self, code: str | None = None, id: int | None = None) -> GiftCard | None:
        """Retrieve a GiftCard by its code or ID.

        This method searches for a gift card in the database using either
        the code or id parameter. Only one parameter should be provided at a time.
        If both are provided, code takes precedence. If neither is provided,
        the method returns None.

        Args:
            code (str | None, optional): The unique code of the gift card to retrieve.
                Defaults to None.
            id (int | None, optional): The ID of the gift card to retrieve.
                Defaults to None.

        Returns:
            GiftCard | None: The GiftCard object if found, otherwise None.
                Returns None if:
                - No matching record is found in the database
                - Neither code nor id is provided
        """
        async with database_connector.get_async_session() as session:
            if code is not None:
                result = await session.execute(
                    select(GiftCard).where(GiftCard.code == code)
                )
                return result.scalar_one_or_none()
            if id is not None:
                result = await session.execute(
                    select(GiftCard).where(GiftCard.id == id)
                )
                return result.scalar_one_or_none()
            return None

gift_card_repository = GiftCardRepository()
