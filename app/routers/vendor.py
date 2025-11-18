from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.vendor import VendorCreate, VendorRead
from ..services.vendors import vendor_service
from ..schemas.vendor import VendorCreate, VendorRead
from pydantic import ValidationError


router = APIRouter(prefix="/vendors", tags=["vendors"])


@router.post("", response_model=VendorRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(payload: dict = Body()):
        vendor_data = VendorCreate.model_validate(payload)
        return await vendor_service.create_vendor(vendor_data)

