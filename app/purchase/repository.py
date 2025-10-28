from http.client import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Session
from app.purchase.model import Purchase


class PurchaseRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_purchase(self, purchase: Purchase) -> Purchase:
        async with self.session.begin():
            self.session.add(purchase)
        await self.session.refresh(purchase)
        return purchase
        
        
    
        