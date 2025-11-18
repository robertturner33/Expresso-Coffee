from ..repositories.vendors import vendor_repository
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate


class VendorService:
    async def create_vendor(self, payload: VendorCreate):
        vendor = await vendor_repository.create(**payload.model_dump())
        return VendorRead.model_validate(vendor)

    async def update_vendor(self, vendor_id: int, payload: VendorUpdate):
        vendor = await vendor_repository.update(vendor_id, **payload.model_dump())
        if vendor is None:
            return None
        return VendorRead.model_validate(vendor)


vendor_service = VendorService()
