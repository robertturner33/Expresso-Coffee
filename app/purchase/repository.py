from sqlalchemy.ext.asyncio import AsyncSession
from app.purchase.model import Purchase


class PurchaseRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_purchase(self, data: dict) -> Purchase:
        purchase = Purchase(**data)
        self.session.add(purchase)
        await self.session.commit()
        await self.session.refresh(purchase)
        return purchase
