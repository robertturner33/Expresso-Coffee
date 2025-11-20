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


gift_card_repository = GiftCardRepository()
