from ..repositories.vendors import vendor_repository
from ..schemas.vendors import VendorCreate, VendorRead


class VendorService:
    async def create_vendor(self, payload: VendorCreate):
        vendor = await vendor_repository.create(**payload.model_dump())
        return VendorRead.model_validate(vendor)


vendor_service = VendorService()
