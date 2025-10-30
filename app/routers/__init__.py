from fastapi import APIRouter
from .customer import router as customer_router

router = APIRouter()
router.include_router(customer_router)
