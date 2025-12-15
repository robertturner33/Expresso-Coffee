from fastapi import APIRouter
from ..schemas.base import ItemQuantitySchema
from ..schemas.customers import CustomerCreateSchema, CustomerReadSchema, CustomerPatchSchema, CustomerUpdateSchema, CustomerCartReadSchema,  CustomerCartUpdateSchema
from ..services.customers import CustomerService

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("", response_model=CustomerReadSchema, status_code=201)
async def create(payload: CustomerCreateSchema) -> CustomerReadSchema:
    return await CustomerService.create(payload)


@router.patch("/{id}/cart", response_model=CustomerCartReadSchema, status_code=201)
async def add_to_cart(id: int, payload: CustomerCartUpdateSchema) -> CustomerCartReadSchema:
    return await CustomerService.add_to_cart(id, payload)


@router.patch("/{id}", response_model=CustomerReadSchema)
async def update(id: int, payload: CustomerUpdateSchema) -> CustomerReadSchema:
 
    return await CustomerService.update(id, payload)
