from fastapi import APIRouter, status, HTTPException
from ..schemas.customer import CustomerCreate, CustomerRead
from ..service.customer import customer_service
from app.exceptions import BadRequest

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_customer(payload: CustomerCreate) -> CustomerRead:
    try:
        return await customer_service.create_customer(payload)
    except BadRequest as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
