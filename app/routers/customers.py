from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.customer import CustomerCreate, CustomerRead, CustomerUpdate
from ..services.customers import customer_service
from pydantic import ValidationError
from ..exceptions import NotFoundError

router = APIRouter(prefix="/customers", tags=["customers"])

@router.get("", response_model=list[CustomerRead], status_code=status.HTTP_200_OK)
async def list_customers():
    return await customer_service.list_customers()

@router.get("/{customer_id}", response_model=CustomerRead, status_code=status.HTTP_200_OK)
async def get_customer(customer_id: int):
    try:
        return await customer_service.get_customer(customer_id)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(payload: dict = Body()):
    try:
        vendor_data = CustomerCreate.model_validate(payload)
        return await customer_service.create_customer(vendor_data)
    except ValidationError as e:
        messages = [err["msg"] for err in e.errors()]
        raise HTTPException(status_code=400, detail=messages or ["Invalid input"])


@router.patch("/{customer_id}", response_model=CustomerRead, status_code=status.HTTP_200_OK)
async def update_customer(customer_id: int, payload: dict = Body()):
    try:
        customer_data = CustomerUpdate.model_validate(payload)
        return await customer_service.update_customer(customer_id, customer_data)
    except ValidationError as e:
        messages = [err["msg"] for err in e.errors()]
        raise HTTPException(status_code=400, detail=messages or ["Invalid input"])
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
