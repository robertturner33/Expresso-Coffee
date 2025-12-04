from ..repositories.vendors import vendor_repository
from ..schemas.vendors import VendorCreate, VendorRead, VendorUpdate
from ..validators import name_validator
from ..exceptions import BadRequestError, UnprocessableEntityError, NotFoundError
from ..models.vendor import Vendor, Address, Contact
from sqlalchemy.exc import IntegrityError


class VendorService:
    async def create_vendor(self, payload: VendorCreate):
        data = payload.model_dump()
        try:
            validated_name = name_validator(data.get("company_name"))
        except Exception as e:
            raise UnprocessableEntityError(str(e))

        if validated_name is None:
            raise UnprocessableEntityError("Invalid company_name")

        addresses = [Address(**addr) for addr in data.get("addresses", [])]
        contacts = [Contact(**c) for c in data.get("contacts", [])]

        vendor_payload = {
            "company_name": validated_name,
            "addresses": addresses,
            "contacts": contacts,
        }

        try:
            vendor = await vendor_repository.create(**vendor_payload)
        except Exception as e:
            msg = str(e)
            if (
                isinstance(e, IntegrityError)
                or "duplicate key value" in msg
                or "UniqueViolationError" in msg
            ):
                raise UnprocessableEntityError("company name already exists")
            raise

        return VendorRead.model_validate(vendor)

    async def update_vendor(self, vendor_id: int, payload: VendorUpdate):
        update_data = payload.model_dump(exclude_unset=True)
        if "addresses" in update_data:
            update_data["addresses"] = [Address(**a) for a in update_data["addresses"]]
        if "contacts" in update_data:
            update_data["contacts"] = [Contact(**c) for c in update_data["contacts"]]

        try:
            vendor = await vendor_repository.update(vendor_id, **update_data)
        except Exception as e:
            msg = str(e)
            if (
                isinstance(e, IntegrityError)
                or "duplicate key value" in msg
                or "UniqueViolationError" in msg
            ):
                raise UnprocessableEntityError("company name already exists")
            raise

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

        try:
            vendor = await vendor_repository.update_name(vendor_id, validated_name)
        except Exception as e:
            msg = str(e)
            if (
                isinstance(e, IntegrityError)
                or "duplicate key value" in msg
                or "UniqueViolationError" in msg
            ):
                raise UnprocessableEntityError("company name already exists")
            raise

        if vendor is None:
            raise NotFoundError("Vendor with name '{company_name}'")
        return VendorRead.model_validate(vendor)

    async def get_vendor_by_name(self, company_name: str):
        vendor = await vendor_repository.get_by_name(company_name)
        if vendor is None:
            raise NotFoundError(f"Vendor with name '{company_name}'")
        return VendorRead.model_validate(vendor)


vendor_service = VendorService()
