from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from ..models.vendor import Vendor, Address, Contact
from ..db import get_session


class VendorRepository:
    async def create(self, **vendor) -> Vendor:
        async with get_session() as session:
            new_vendor = Vendor(**vendor)
            session.add(new_vendor)
            await session.commit()
            await session.refresh(new_vendor)
            return new_vendor


vendor_repository = VendorRepository()
