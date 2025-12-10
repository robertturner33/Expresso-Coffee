from fastapi import APIRouter, Body
from ..schemas.customers import (
    CustomerCreateSchema,
    CustomerReadSchema,
    CustomerUpdateSchema,
    CustomerPatchSchema,
)
from ..schemas.products import ProductItemCreateSchema, ProductItemReadSchema
from ..services.customers import CustomerService

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("", response_model=CustomerReadSchema, status_code=201)
async def create(payload: CustomerCreateSchema) -> CustomerReadSchema:
    return await CustomerService.create(payload)


@router.patch("/{id}/cart", response_model=list[ProductItemReadSchema], status_code=201)
async def add_to_cart(
    id: int, payload: ProductItemCreateSchema
) -> list[ProductItemReadSchema]:
    return await CustomerService.add_to_cart(id, payload)


@router.patch("/{id}", response_model=CustomerReadSchema)
async def update(id: int, payload: CustomerPatchSchema) -> CustomerReadSchema:

    return await CustomerService.update(id, payload)


@router.patch("/{id}/name", response_model=CustomerReadSchema)
async def update_customer_name(id: int, payload: dict = Body()):
    """Patch endpoint to update the customer's first and/or last name."""
    first_name = payload.get("first_name")
    last_name = payload.get("last_name")
    return await CustomerService.update_customer_name(id, first_name, last_name)


@router.patch("/{id}/email", response_model=CustomerReadSchema)
async def update_customer_email(id: int, payload: dict = Body()):
    """Patch endpoint to update the customer's email."""
    email = payload.get("email")
    return await CustomerService.update_customer_email(id, email)
