from .gc_repository import CustomerRepository
from .gc_schemas import CustomerCreate


class CustomerService:
    def __init__(self, repo: CustomerRepository):
        self.repo = repo

    async def create_customer(self, payload: CustomerCreate):
        return await self.repo.create(name=payload.name)
