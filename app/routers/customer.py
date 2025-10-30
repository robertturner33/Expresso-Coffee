from fastapi import APIRouter, Depends, HTTPException, status
from ..schemas.customer import CustomerCreate, CustomerRead
from ..service.customer import customer_service

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_customer(payload: CustomerCreate):
    return await customer_service.create_customer(payload)
