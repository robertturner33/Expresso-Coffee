from fastapi import APIRouter
from ..schemas.customers import (
    CustomerCreateSchema,
    CustomerReadSchema,
    CustomerUpdateSchema,
    CustomerDirectUpdateSchema,
)
from ..schemas.products import ProductItemCreateSchema, ProductItemReadSchema
from ..services.customers import CustomerService

router = APIRouter(prefix="/customers", tags=["customers"])

@router.post("", response_model=CustomerReadSchema, status_code=201)
async def create(payload: CustomerCreateSchema) -> CustomerReadSchema:
    return await CustomerService.create(payload)


@router.patch("/{id}/cart", response_model=list[ProductItemReadSchema], status_code=201)
async def add_to_cart(id: int, payload: ProductItemCreateSchema) -> list[ProductItemReadSchema]:
    return await CustomerService.add_to_cart(id, payload)

@router.patch("/{id}", response_model=CustomerReadSchema)
async def update(id: int, payload: dict) -> CustomerReadSchema:
    if "updates" in payload and isinstance(payload.get("updates"), list):
        update_obj = {item.get("field"): item.get("value") for item in payload["updates"]}
    else:
        update_obj = {
            k: v
            for k, v in payload.items()
            if k in {"first_name", "last_name", "email", "phone_number"} and v is not None
        }
    return await CustomerService.update(id, update_obj)
