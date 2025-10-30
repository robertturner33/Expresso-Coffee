from fastapi import APIRouter

from .customer import router as customer_router

root_router = APIRouter()

root_router.include_router(customer_router)