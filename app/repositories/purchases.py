from ..models.purchase import Purchase, PurchaseProduct
from ..db import database_connector


class PurchaseRepository:

    async def create_purchase(self, data: dict) -> Purchase:
        async with database_connector.get_async_session() as session:
            product_list = data.pop('product_list', None)
            purchase = Purchase(**data)
            session.add(purchase)
            await session.flush()
            for product in product_list:
                purchase_product = PurchaseProduct(**product, purchase_id=purchase.id)
                session.add(purchase_product)
            await session.commit()
            await session.refresh(purchase)
            return purchase


purchases_repository = PurchaseRepository()
