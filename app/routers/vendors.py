from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate
from ..services.vendors import vendor_service
from ..validators import name_validator


router = APIRouter(prefix="/vendors", tags=["vendors"])


@router.post("", response_model=VendorRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(payload: dict = Body()):
    """Create endpoint crates a vendor record."""
    vendor_data = VendorCreate.model_validate(payload)
    return await vendor_service.create_vendor(vendor_data)


@router.patch("/{id}", response_model=VendorRead)
async def update_vendor(id: int, payload: dict = Body()):
    """PATCH endpoint for partial updates to a vendor. Clients may send
    only the fields they want to change (company_name, addresses, contacts).
    """
    vendor_data = VendorUpdate.model_validate(payload)
    updated = await vendor_service.update_vendor(id, vendor_data)
    if updated is None:
        raise HTTPException(status_code=404, detail="Vendor not found")
    return updated


@router.patch("/{id}/name", response_model=VendorRead)
async def update_vendor_name(id: int, payload: dict = Body()):
    """Patch endpoint to update only the vendor's company_name."""
    company_name = payload.get("company_name")
    if company_name is None:
        raise HTTPException(status_code=400, detail="'company_name' is required")

    try:
        validated_name = name_validator(company_name)
    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))

    if validated_name is None:
        raise HTTPException(status_code=422, detail="Invalid company_name")

    updated = await vendor_service.update_vendor_name(id, validated_name)
    if updated is None:
        raise HTTPException(status_code=404, detail="Vendor not found")
    return updated
