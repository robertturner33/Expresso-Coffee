from ..repositories.vendors import vendor_repository
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate
from ..validators import name_validator
from ..exceptions import NotFoundError


class VendorService:
    async def create_vendor(self, payload: VendorCreate):
        vendor = await vendor_repository.create(**payload.model_dump())
        return VendorRead.model_validate(vendor)

    async def update_vendor(self, vendor_id: int, payload: VendorUpdate):
        update_data = payload.model_dump(exclude_unset=True)
        vendor = await vendor_repository.update(vendor_id, **update_data)
        if vendor is None:
            raise NotFoundError(f"Vendor with id {vendor_id}")
        return VendorRead.model_validate(vendor)

    async def update_vendor_name(self, vendor_id: int, company_name: str):
        vendor = await vendor_repository.update_name(vendor_id, company_name)
        if vendor is None:
            raise NotFoundError(f"Vendor with id {vendor_id}")
        return VendorRead.model_validate(vendor)


vendor_service = VendorService()
