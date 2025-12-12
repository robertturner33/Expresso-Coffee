from typing import Sequence
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from ..models.purchase import Purchase, PurchaseDrink, PurchaseProduct
from ..models.gift_card import GiftCard
from ..db import database_connector


class PurchaseRepository:
    _instance: "PurchaseRepository | None" = None

    def __new__(cls) -> "PurchaseRepository":
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    async def create(cls, **data) -> Purchase:
        async with database_connector.get_async_session() as session:
            drinks_data = data.pop("drinks", [])
            products_data = data.pop("products", [])

            purchase = Purchase(**data)
            session.add(purchase)
            await session.flush()

            for product in products_data:
                product_obj = PurchaseProduct(
                    id=product.get("id"),
                    quantity=product.get("quantity"),
                    purchase_id=purchase.id,
                )
                session.add(product_obj)

            for drink in drinks_data:
                drink_obj = PurchaseDrink(
                    id=drink.get("id"),
                    quantity=drink.get("quantity"),
                    purchase_id=purchase.id,
                )
                session.add(drink_obj)

            await session.commit()
            await session.refresh(purchase)
            return purchase
    
    @classmethod
    async def get(cls, id: int) -> Purchase | None:
        async with database_connector.get_async_session() as session:
            query = select(Purchase).where(Purchase.id == id)
            result = await session.execute(query)
            return result.scalar_one_or_none()
        
    @classmethod
    async def bulk_get(cls, **kwargs) -> Sequence[Purchase]:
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
