from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from .vendor_models import Vendor, Address, Contact
from .vendor_schemas import VendorCreate


class VendorRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, vendor: VendorCreate) -> Vendor:
        new_vendor = Vendor(
            companyname=vendor.companyname,
            addresses=[Address(**addr.model_dump()) for addr in vendor.addresses],
            contacts=[Contact(**cont.model_dump()) for cont in vendor.contacts],
        )
        self.session.add(new_vendor)
        try:
            await self.session.commit()
            await self.session.refresh(
                new_vendor, attribute_names=["addresses", "contacts"]
            )
            return new_vendor
        except IntegrityError:
            await self.session.rollback()
            raise
