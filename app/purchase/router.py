from fastapi import APIRouter, Depends, status
from app.purchase.schema import PurchaseCreate, PurchaseView
from app.purchase.service import PurchaseService, get_purchase_service

router = APIRouter(prefix="/purchases", tags=["Purchases"])

@router.post("/", response_model=PurchaseView, status_code=status.HTTP_201_CREATED)
async def create_purchase(payload: PurchaseCreate, purchase_service: PurchaseService = Depends(get_purchase_service)):
    return await purchase_service.create_purchase(payload)

