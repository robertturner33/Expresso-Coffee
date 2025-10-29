from sqlalchemy.ext.asyncio import AsyncSession
from app.purchase.repository import PurchaseRepository
from app.purchase.schema import PurchaseCreate
from app.purchase.model import Purchase


class PurchaseService:
    def __init__(self, session: AsyncSession):
        self.repo = PurchaseRepository(session)

    async def create_purchase(self, payload: PurchaseCreate) -> Purchase:
        data = payload.model_dump()
        data["products"] = [p.model_dump() for p in payload.products]
        return await self.repo.create_purchase(data)
