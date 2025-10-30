from ..models.customer import Customer
from ..db import database_connector


class CustomerRepository:
    async def create(self, **customer) -> Customer:
        async with database_connector.get_session() as session:
            new_customer = Customer(**customer)
            session.add(new_customer)
            await session.commit()
            await session.refresh(new_customer)
            return new_customer


customer_repository = CustomerRepository()
