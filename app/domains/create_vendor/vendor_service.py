from app.domains.create_vendor.vendor_repository import VendorRepository
from app.domains.create_vendor.vendor_schemas import VendorCreate, VendorRead
from sqlalchemy.ext.asyncio import AsyncSession


class VendorService:
    def __init__(self, session: AsyncSession):
        self.repo = VendorRepository(session)

    async def create_vendor(self, payload: VendorCreate):
        vendor = await self.repo.create(payload)
        return VendorRead.model_validate(vendor)
