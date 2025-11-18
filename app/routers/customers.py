from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.customer import CustomerCreate, CustomerRead
from ..services.customers import customer_service
from pydantic import ValidationError

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(payload: dict = Body()):
    try:
        vendor_data = CustomerCreate.model_validate(payload)
        return await customer_service.create_customer(vendor_data)
    except ValidationError as e:
        messages = [err["msg"] for err in e.errors()]
        raise HTTPException(status_code=400, detail=messages or ["Invalid input"])
