from app.domains.create_vendor.vendor_repository import VendorRepository
from app.domains.create_vendor.vendor_schemas import VendorCreate
from sqlalchemy.ext.asyncio import AsyncSession


class VendorService:
    def __init__(self, session: AsyncSession):
        self.repo = VendorRepository(session)

    async def create_vendor(self, payload: VendorCreate):
        return await self.repo.create(payload)
