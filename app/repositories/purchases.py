from ..models.purchase import Purchase
from ..db import database_connector


class PurchaseRepository:

    async def create_purchase(self, data: dict) -> Purchase:
        async with database_connector.get_async_session() as session:
            purchase = Purchase(**data)
            session.add(purchase)
            await session.commit()
            await session.refresh(purchase)
            return purchase


purchases_repository = PurchaseRepository()
