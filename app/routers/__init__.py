from fastapi import APIRouter
from ..routers.vendor import vendor_router

root_router = APIRouter()
root_router.include_router(vendor_router)
