from fastapi import APIRouter
from ..routers.customer import customer_router

router = APIRouter()
router.include_router(customer_router)
