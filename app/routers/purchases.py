from fastapi import APIRouter, status, Depends
from ..schemas.purchases import PurchaseCreate, PurchaseReadSchema, PurchaseGetParamsSchema
from ..services.purchases import purchases_service

router = APIRouter(prefix="/purchases", tags=["Purchases"])


@router.post("", response_model=PurchaseReadSchema, status_code=status.HTTP_201_CREATED)
async def create(payload: PurchaseCreate) -> PurchaseReadSchema:
    return await purchases_service.create(payload)


@router.get("/{purchase_id}", response_model=PurchaseReadSchema, status_code=status.HTTP_200_OK)
async def get_by_id(purchase_id: int) -> PurchaseReadSchema:
    return await purchases_service.get_by_id(purchase_id)


@router.get("", response_model=list[PurchaseReadSchema], status_code=status.HTTP_200_OK)
async def bulk_get(params: PurchaseGetParamsSchema = Depends()) -> list[PurchaseReadSchema]:
    return await purchases_service.bulk_get(params)