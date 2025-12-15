from ..repositories.vendors import vendor_repository
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate
from ..exceptions import NotFoundError


class VendorService:
    async def create_vendor(self, payload: VendorCreate):
        vendor = await vendor_repository.create(**payload.model_dump())
        return VendorRead.model_validate(vendor)

    async def update_vendor(self, vendor_id: int, payload: VendorUpdate):
        vendor = await vendor_repository.update(vendor_id, **payload.model_dump()) # type: ignore
        if vendor is None:
            raise NotFoundError("Vendor not found")
        return VendorRead.model_validate(vendor)

    async def update_vendor_name(self, vendor_id: int, company_name: str):
        vendor = await vendor_repository.update(vendor_id, company_name=company_name)
        if vendor is None:
            raise NotFoundError("Vendor with name '{company_name}'")
        return VendorRead.model_validate(vendor)

    async def get_vendor_by_name(self, company_name: str):
        vendor = await vendor_repository.get_by_name(company_name)
        if vendor is None:
            raise NotFoundError(f"Vendor with name '{company_name}'")
        return VendorRead.model_validate(vendor)


vendor_service = VendorService()
