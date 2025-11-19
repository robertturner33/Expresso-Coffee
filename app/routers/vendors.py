from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate
from ..services.vendors import vendor_service


router = APIRouter(prefix="/vendors", tags=["vendors"])


@router.post("", response_model=VendorRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(payload: dict = Body()):
    vendor_data = VendorCreate.model_validate(payload)
    return await vendor_service.create_vendor(vendor_data)


@router.put("/{id}", response_model=VendorRead)
async def update_vendor(id: int, payload: dict = Body()):
    vendor_data = VendorUpdate.model_validate(payload)
    updated = await vendor_service.update_vendor(id, vendor_data)
    if updated is None:
        raise HTTPException(status_code=404, detail="Vendor not found")
    return updated
