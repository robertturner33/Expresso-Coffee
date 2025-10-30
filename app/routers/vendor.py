from fastapi import APIRouter, status
from ..schemas.vendor import VendorCreate, VendorRead
from ..service.vendor import vendor_service

from ..schemas.vendor import VendorCreate, VendorRead


vendor_router = APIRouter(prefix="/vendors", tags=["vendors"])


@vendor_router.post("/", response_model=VendorRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(vendor: VendorCreate):
    return await vendor_service.create_vendor(vendor)
