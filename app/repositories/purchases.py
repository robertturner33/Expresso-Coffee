from sqlalchemy import select
from sqlalchemy.orm import selectinload
from ..models.purchase import Purchase, PurchaseDrink, PurchaseProduct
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


purchases_repository = PurchaseRepository()
