from sqlalchemy import select
from ..models.purchase import Purchase, PurchaseProduct
from ..db import database_connector


class PurchaseRepository:

    async def create_purchase(self, data: dict) -> Purchase:
        async with database_connector.get_async_session() as session:
            product_list = data.pop('products', None)
            purchase = Purchase(**data)
            session.add(purchase)
            await session.flush()
            for product in product_list:
                purchase_product = PurchaseProduct(**product, purchase_id=purchase.id)
                session.add(purchase_product)
            await session.commit()
            await session.refresh(purchase)
            return purchase
        
    async def get_purchase_by_id(self, purchase_id: int) -> Purchase | None:
        async with database_connector.get_async_session() as session:
                stmt = select(Purchase).where(Purchase.id == purchase_id)
                result = await session.execute(stmt)
                purchase = result.scalar_one_or_none()
                return purchase


purchases_repository = PurchaseRepository()
