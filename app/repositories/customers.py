from ..models.customer import Customer, Cart, CartProduct
from ..db import DatabaseConnector
from sqlalchemy import select, update
from sqlalchemy.orm import selectinload
from ..db import database_connector


class CustomersRepository:
    _instance: "CustomersRepository | None" = None

    def __new__(cls) -> "CustomersRepository":
        """Ensures a single instance is created.

        Returns:
            CustomerRepository: Existing or newly created singleton instance.
        """
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    async def create(cls, **create_data) -> Customer:
        async with DatabaseConnector.get_async_session() as session:
            customer = Customer(**create_data)
            session.add(customer)
            await session.flush()
            cart = Cart(id=customer.id)
            session.add(cart)
            await session.commit()
            await session.refresh(customer)
            await session.refresh(cart)
            return customer

    async def get_by_id(self, customer_id: int) -> Customer | None:
        async with DatabaseConnector.get_async_session() as session:
            stmt = select(Customer).where(Customer.id == customer_id)
            result = await session.execute(stmt)
            customer = result.scalar_one_or_none()
            return customer

    async def update(self, customer_id: int, **update_data) -> Customer | None:
        async with DatabaseConnector.get_async_session() as session:
            stmt = (
                update(Customer)
                .where(Customer.id == customer_id)
                .values(**update_data)
                .returning(Customer)
            )
            result = await session.execute(stmt)
            await session.commit()
            return result.scalar_one_or_none()

    @classmethod
    async def add_to_cart(
        cls, customer_or_cart: int | Customer | Cart, product_id: int, quantity: int = 1
    ) -> Cart | None:

        async with DatabaseConnector.get_async_session() as session:
            cart: Cart | None = None
            if isinstance(customer_or_cart, Cart):
                cart = customer_or_cart

            elif isinstance(customer_or_cart, Customer):
                cart = customer_or_cart.cart
            else:
                customer = (
                    await session.execute(
                        select(Customer).where(Customer.id == customer_or_cart)
                    )
                ).scalar_one_or_none()
                if not customer:
                    return
                cart = customer.cart
            if existing_item := next(
                (item for item in cart.product_list if item.product_id == product_id),
                None,
            ):
                existing_item.quantity += quantity

            else:
                cart_item = CartProduct(
                    cart_id=cart.id, product_id=product_id, quantity=quantity
                )
                session.add(cart_item)

            await session.commit()
            await session.refresh(cart)
            return cart

    async def update_name(
        self, customer_id: int, customer_name: str
    ) -> Customer | None:
        """Update only the customer's name without modifying any other fields."""

        async with database_connector.get_session() as session:
            stmt = (
                select(Customer)
                .options(
                    selectinload(Customer.addresses), selectinload(Customer.contacts)
                )
                .where(Customer.id == customer_id)
            )

            result = await session.execute(stmt)
            customer = result.scalar_one_or_none()

            if customer is None:
                return None

            customer.customer_name = customer_name

            session.add(customer)
            await session.commit()
            await session.refresh(customer)

            stmt = (
                select(Customer)
                .options(
                    selectinload(Customer.addresses), selectinload(Customer.contacts)
                )
                .where(Customer.id == customer.id)
            )
            result = await session.execute(stmt)
            updated_customer = result.scalar_one()
            return updated_customer
