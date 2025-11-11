from ..models.gift_card import Gift_Card
from app.db import database_connector


class GiftCardRepository:
    async def create(self, **create_data) -> Gift_Card:
        async with database_connector.get_session() as session:
            new_gift_card = Gift_Card(**create_data)
            session.add(new_gift_card)
            await session.commit()
            await session.refresh(new_gift_card)
            return new_gift_card


gift_card_repository = GiftCardRepository()    
