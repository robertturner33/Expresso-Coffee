from ..models.customer import Customer
from ..db import database_connector


class CustomerRepository:
    async def create_customer(self, **customer_data) -> Customer:
        async with database_connector.get_async_session() as session:
            new_customer = Customer(**customer_data)
            session.add(new_customer)
            await session.commit()
            await session.refresh(new_customer)
            return new_customer


customer_repository = CustomerRepository()
