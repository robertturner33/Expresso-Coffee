from ..models.customer import Customer
from ..db import database_connector
from sqlalchemy.future import select
from ..exceptions import NotFoundError


class CustomerRepository:
    async def create_customer(self, **customer_data) -> Customer:
        async with database_connector.get_async_session() as session:
            new_customer = Customer(**customer_data)
            session.add(new_customer)
            await session.commit()
            await session.refresh(new_customer)
            return new_customer

    async def get_customer_by_id(self, customer_id: int) -> Customer | None:
        async with database_connector.get_async_session() as session:
            stmt = select(Customer).where(Customer.id == customer_id)
            result = await session.execute(stmt)
            customer = result.scalar_one_or_none()
            return customer

    async def list_customers(self) -> list[Customer]:
        async with database_connector.get_async_session() as session:
            stmt = select(Customer)
            result = await session.execute(stmt)
            return [row[0] for row in result.fetchall()]

    async def update_customer(self, customer_id: int, **update_data) -> Customer | None:
        async with database_connector.get_async_session() as session:
            stmt = select(Customer).where(Customer.id == customer_id)
            result = await session.execute(stmt)
            customer = result.scalar_one_or_none()
            
            if not customer:
                return None
            
          
            for key, value in update_data.items():
                if value is not None and key != 'lifetime_spent':  
                    setattr(customer, key, value)
            
            await session.commit()
            await session.refresh(customer)
            return customer


customer_repository = CustomerRepository()
