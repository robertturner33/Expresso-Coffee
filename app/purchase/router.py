from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.purchase.schema import PurchaseCreate, PurchaseOut
from app.purchase.service import PurchaseService

router = APIRouter(prefix="/purchases", tags=["purchases"])

@router.post("/", response_model=PurchaseOut, status_code=status.HTTP_201_CREATED)
async def create_purchase(payload: PurchaseCreate, session: AsyncSession = Depends(get_session)):
    try:
        svc = PurchaseService(session)
        purchase = await svc.create_purchase(payload)
        return purchase
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {e}")
