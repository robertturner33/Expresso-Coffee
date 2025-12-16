from fastapi import APIRouter, status, Depends
from ..schemas.purchases import (
    PurchaseCreateSchema,
    PurchaseReadSchema,
    PurchaseGetParamsSchema,
    PurchaseUpdateSchema,
)
from ..services.purchases import PurchaseService

router = APIRouter(prefix="/purchases", tags=["Purchases"])


@router.post("", response_model=PurchaseReadSchema, status_code=status.HTTP_201_CREATED)
async def create(payload: PurchaseCreateSchema) -> PurchaseReadSchema:
    return await PurchaseService.create(payload)


@router.get(
    "/{purchase_id}", response_model=PurchaseReadSchema, status_code=status.HTTP_200_OK
)
async def get_by_id(purchase_id: int) -> PurchaseReadSchema:
    return await PurchaseService.get_by_id(purchase_id)


@router.get("", response_model=list[PurchaseReadSchema], status_code=status.HTTP_200_OK)
async def bulk_get(
    params: PurchaseGetParamsSchema = Depends(),
) -> list[PurchaseReadSchema]:
    return await PurchaseService.bulk_get(params)


@router.patch("/{id}", response_model=PurchaseReadSchema)
async def update(id: int, payload: PurchaseUpdateSchema) -> PurchaseReadSchema:
    return await PurchaseService.update(id, payload)
