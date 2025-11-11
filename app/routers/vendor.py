from fastapi import APIRouter, status, HTTPException
from ..schemas.vendor import VendorCreate, VendorRead
from ..service.vendor import vendor_service
from ..schemas.vendor import VendorCreate, VendorRead
from app.exceptions import BadRequest


router = APIRouter(prefix="/vendors", tags=["vendors"])


@router.post("", response_model=VendorRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(vendor: VendorCreate):
    try:
        return await vendor_service.create_vendor(vendor)
    except BadRequest as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
