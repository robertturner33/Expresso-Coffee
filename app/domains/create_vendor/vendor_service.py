from app.domains.create_vendor.vendor_repository import vendor_repository
from app.domains.create_vendor.vendor_schemas import VendorCreate
from app.domains.create_vendor.vendor_models import Vendor


class VendorService:
    def __init__(self, repo: vendor_repository):
        self.repo = repo

    async def create_vendor(self, payload: VendorCreate) -> Vendor:
        return await self.repo.create(payload)
