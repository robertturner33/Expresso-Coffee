from ..repositories.vendors import vendor_repository
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate
from ..validators import name_validator
from ..exceptions import BadRequestError, UnprocessableEntityError, NotFoundError


class VendorService:
    async def create_vendor(self, payload: VendorCreate):
        vendor = await vendor_repository.create(**payload.model_dump())
        return VendorRead.model_validate(vendor)

    async def update_vendor(self, vendor_id: int, payload: VendorUpdate):
        update_data = payload.model_dump(exclude_unset=True)
        vendor = await vendor_repository.update(vendor_id, **update_data)
        if vendor is None:
            raise NotFoundError("Vendor not found")
        return VendorRead.model_validate(vendor)

    async def update_vendor_name(self, vendor_id: int, company_name: str | None):
        if company_name is None:
            raise BadRequestError(message="'company_name' is required")

        try:
            validated_name = name_validator(company_name)
        except Exception as e:
            raise UnprocessableEntityError(str(e))

        if validated_name is None:
            raise UnprocessableEntityError("Invalid company_name")

        vendor = await vendor_repository.update_name(vendor_id, validated_name)
        if vendor is None:
            raise NotFoundError("Vendor not found")
        return VendorRead.model_validate(vendor)

    async def get_vendor_by_name(self, company_name: str):
        vendor = await vendor_repository.get_by_name(company_name)
        if vendor is None:
            raise NotFoundError(f"Vendor with name '{company_name}' not found")
        return VendorRead.model_validate(vendor)


vendor_service = VendorService()
