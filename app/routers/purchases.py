from fastapi import APIRouter, status
from ..schemas.purchases import PurchaseCreate, PurchaseRead
from ..services.purchases import purchases_service

router = APIRouter(prefix="/purchases", tags=["purchases"])


@router.post("", response_model=PurchaseRead, status_code=status.HTTP_201_CREATED)
async def create_purchase(payload: PurchaseCreate):
    return await purchases_service.create_purchase(payload)

@router.get("/{purchase_id}", response_model=PurchaseRead, status_code=status.HTTP_200_OK)
async def get_purchase_by_id(purchase_id: int):
    return await purchases_service.get_purchase_by_id(purchase_id)
