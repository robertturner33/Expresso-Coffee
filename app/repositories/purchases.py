from typing import Sequence
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from ..models.purchase import Purchase, PurchaseProduct
from ..models.gift_card import GiftCard
from ..db import database_connector


class PurchaseRepository:

    async def create(self, data: dict) -> Purchase:
        async with database_connector.get_async_session() as session:
            product_list = data.pop("products", None)
            purchase = Purchase(**data)
            session.add(purchase)
            await session.flush()
            for product in product_list:
                purchase_product = PurchaseProduct(**product, purchase_id=purchase.id)
                session.add(purchase_product)
            await session.commit()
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
