from typing import Sequence
from sqlalchemy import delete, select, update
from ..models.purchase import Purchase, PurchaseDrink, PurchaseProduct
from ..models.gift_card import GiftCard
from ..db import database_connector
from sqlalchemy.dialects.postgresql import insert as pg_insert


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
                base_query = base_query.join(GiftCard).where(
                    GiftCard.code == gift_card_code
                )
            res = await session.execute(base_query)
            return res.scalars().all()

    @classmethod
    async def replace_products(cls, purchase_id: int, products: list[dict]) -> None:
        """
        Replace all purchase_products rows for a purchase with the provided list.
        Each product dict must contain: {"id": <product_id>, "quantity": <qty>}
        """
        async with database_connector.get_async_session() as session:
            await session.execute(
                delete(PurchaseProduct).where(PurchaseProduct.purchase_id == purchase_id)
            )

            if products:
                rows = [
                    {
                        "purchase_id": purchase_id,
                        "id": p["id"],               
                        "quantity": p["quantity"],
                    }
                    for p in products
                ]
                await session.execute(pg_insert(PurchaseProduct).values(rows))

            await session.commit() 

    @classmethod
    async def replace_drinks(cls, purchase_id: int, drinks: list[dict]) -> None:
        """
        Replace all purchase_drinks rows for a purchase with the provided list.
        Each drink dict must contain: {"id": <drink_id>, "quantity": <qty>}
        """
        async with database_connector.get_async_session() as session:
            # remove existing
            await session.execute(
                delete(PurchaseDrink).where(PurchaseDrink.purchase_id == purchase_id)
            )

            if drinks:
                rows = [
                    {
                        "purchase_id": purchase_id,
                        "id": d["id"],              # drink id (FK to drinks.id)
                        "quantity": d["quantity"],
                    }
                    for d in drinks
                ]
                await session.execute(pg_insert(PurchaseDrink).values(rows))

            await session.commit()
       
    @classmethod
    async def update(cls, purchase_id: int, **update_data) -> Purchase | None:
        async with database_connector.get_async_session() as session:
            stmt = (
                update(Purchase)
                .where(Purchase.id == purchase_id)
                .values(**update_data)
                .returning(Purchase)
            )
            result = await session.execute(stmt)
            await session.commit()
            return result.scalar_one_or_none()
        
    
