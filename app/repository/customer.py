from sqlalchemy import select
from ..models.customer import Customer
from ..db import get_session


class CustomerRepository:
    async def create(self, **customer) -> Customer:
        async with get_session() as session:
            new_customer = Customer(**customer)
            session.add(new_customer)
            await session.commit()
            await session.refresh(new_customer)
            return new_customer


customer_repository = CustomerRepository()
