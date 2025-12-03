from fastapi import APIRouter, status, Body
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate
from ..services.vendors import vendor_service


router = APIRouter(prefix="/vendors", tags=["Vendors"])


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
    return await vendor_service.update_vendor(id, vendor_data)


@router.patch("/{id}/name", response_model=VendorRead)
async def update_vendor_name(id: int, payload: dict = Body()):
    """Patch endpoint to update only the vendor's company_name."""
    company_name = payload.get("company_name")
    return await vendor_service.update_vendor_name(id, company_name)


@router.get("/{company_name}", response_model=VendorRead)
async def get_vendor_by_name(company_name: str):
    """Get a vendor by company name."""
    return await vendor_service.get_vendor_by_name(company_name)
