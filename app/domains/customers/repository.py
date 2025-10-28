from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Customer
from decimal import Decimal
from app.domains.customers.models import Customer
from app.domains.customers.schemas import CustomerCreate


class CustomerRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, customer: CustomerCreate) -> Customer:
        new_customer = Customer(**customer.model_dump())
        self.session.add(new_customer)
        try:
            await self.session.commit()
            await self.session.refresh(new_customer)
            return new_customer
        except IntegrityError:
            await self.session.rollback()
            raise

    async def get_by_id(self, id: int) -> Customer | None:
        result = await self.session.get(Customer, id)
        return result
