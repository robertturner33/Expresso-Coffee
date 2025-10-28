from typing import Any, Dict, List
from datetime import datetime
from app.purchase.schema import PurchaseCreate, PurchaseView
from app.purchase.model import Purchase
from app.purchase.repository import PurchaseRepository
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_session
from fastapi import Depends, HTTPException

class PurchaseService:
    def __init__(self, repository: PurchaseRepository):
        self.repo = repository

    async def create_purchase(self, payload: PurchaseCreate | Dict[str, Any]) -> PurchaseView:
        # if isinstance(payload, dict):
        #     data = PurchaseCreate.model_validate(payload).model_dump()
        # else:
        #     data = payload.model_dump()

        # purchase = Purchase(
        #     customer_id=data.get("customer_id"),
        #     promo_code_id=data.get("promo_code_id"),
        #     purchase_date=datetime.utcnow(),
        #     purchase_total=data.get("purchase_total"),
        #     products=data.get("products") or [],
        #     payment_method=data.get("payment_method"),
        # )

        # created = await self.repo.create_purchase(purchase)
        # return PurchaseView.model_validate(created, from_attributes=True)
        if isinstance(payload, dict):
            data = PurchaseCreate.model_validate(payload).model_dump()
        else:
            data = payload.model_dump()
        data.pop("gift_card_id", None)

        purchase = Purchase(**data)
        created = await self.repo.create_purchase(purchase)
        return PurchaseView.model_validate(created, from_attributes=True)
        
def get_purchase_service(session: AsyncSession = Depends(get_session)) -> PurchaseService:
    """FastAPI dependency to inject a fully wired PurchaseService."""
    repo = PurchaseRepository(session)
    return PurchaseService(repo)