from fastapi import APIRouter
from .vendor import router as vendor_router

router = APIRouter()
router.include_router(vendor_router)
