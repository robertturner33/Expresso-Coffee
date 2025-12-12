from ..models.customer import Customer, Cart, CartProduct
from ..db import DatabaseConnector
from sqlalchemy import select, update
from sqlalchemy.dialects.postgresql import insert as pg_insert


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
        cls, customer_or_cart: int | Customer | Cart, products: list[dict] | None = None, drinks: list[dict] | None = None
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
            if products and len(products):
                stmt = (
                     pg_insert(CartProduct)
                    .values([p.copy().update({"cart_id": cart.id}) or p for p in products])
                    )
                stmt = stmt.on_conflict_do_update(
                    index_elements=[CartProduct.id, CartProduct.product_id],
                    set_={"quantity":CartProduct.quantity + stmt.excluded.quantity},
                )
                await session.execute(stmt)
                    
            await session.commit()
            await session.refresh(cart)
            return cart