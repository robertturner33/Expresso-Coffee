from .domains.customers.repository import CustomerRepository
from .domains.customers.schemas import CustomerCreate


class CustomerService:
    def __init__(self, repo: CustomerRepository):
        self.repo = repo

    async def create_customer(self, payload: CustomerCreate):
        return await self.repo.create(
            active=payload.active,
            firstname=payload.firstname,
            lastname=payload.lastname,
            email=payload.email,
            lifetime_spent=payload.lifetime_spent,
        )
