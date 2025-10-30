from ..models.vendor import Vendor
from ..db import database_connector


class VendorRepository:
    async def create(self, **vendor) -> Vendor:
        async with database_connector.get_session() as session:
            new_vendor = Vendor(**vendor)
            session.add(new_vendor)
            await session.commit()
            await session.refresh(new_vendor)
            return new_vendor


vendor_repository = VendorRepository()
