from sqlalchemy import select
from sqlalchemy.orm import selectinload
from ..models.purchase import Purchase, PurchaseProduct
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

    async def get_all_by_gift_card_code(self, code:str):
        ...

purchases_repository = PurchaseRepository()
