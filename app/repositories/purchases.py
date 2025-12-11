from typing import Sequence
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from ..models.purchase import Purchase, PurchaseProduct
from ..models.gift_card import GiftCard
from ..db import database_connector


class PurchaseRepository:

    @classmethod
    async def create(cls, data: dict) -> Purchase:
        async with database_connector.get_async_session() as session:
            drinks_payload = data.pop("drinks", [])
            products_payload = data.pop("products", [])

    
            purchase = Purchase(**data)

            # Attach drinks via relationship BEFORE adding to session / flushing
            purchase.drink_list = [
                PurchaseDrink(
                    drink_id=d["drink_id"],
                    quantity=d["quantity"],
                )
                for d in drinks_payload
            ]

            # Attach products via relationship BEFORE adding to session / flushing
            purchase.product_list = [
                PurchaseProduct(
                    product_id=p["product_id"],
                    quantity=p["quantity"],
                )
                for p in products_payload
            ]

            # Now add purchase (and its children via cascade) to the session
            session.add(purchase)

            # Commit will automatically flush everything in the right order
            await session.commit()

            # Refresh to load DB-generated fields (id, timestamps, etc.)
            await session.refresh(purchase)

            return purchase
    
    async def get(self, id: int) -> Purchase | None:
        async with database_connector.get_async_session() as session:
            query = select(Purchase).where(Purchase.id == id)
            result = await session.execute(query)
            return result.scalar_one_or_none()

    async def bulk_get(self, **kwargs) -> Sequence[Purchase]:
        """
        Retrieve all purchases, optionally filtered by provided filters.
        Args:
            gift_card_code (str | None): If provided, filters purchases associated with the given gift card code.
        Returns:
            Sequence[Purchase]: A list of Purchase instances matching the criteria.
        """
        
        async with database_connector.get_async_session() as session:
            base_query = select(Purchase)
            if gift_card_code := kwargs.get("gift_card_code"):
                base_query = (
                    base_query
                    .join(GiftCard)
                    .where(GiftCard.code == gift_card_code) 
                )
            res = await session.execute(base_query)
            return res.scalars().all()

purchases_repository = PurchaseRepository()
