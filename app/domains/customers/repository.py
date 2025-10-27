from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Customer


class CustomerRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, name: str) -> Customer:
        customer = Customer(name=name)
        self.session.add(customer)
        try:
            await self.session.commit()
            await self.session.refresh(customer)
            return customer
        except IntegrityError:
            await self.session.rollback()
            raise

    async def get_by_id(self, id: int) -> Customer | None:
        result = await self.session.get(Customer, id)
        return result
