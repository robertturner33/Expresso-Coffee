from fastapi import APIRouter
from .vendor import router as vendor_router

root_router = APIRouter()
root_router.include_router(vendor_router)
