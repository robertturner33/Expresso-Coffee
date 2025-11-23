from ..models.customer import Customer, Cart, CartProduct
from ..db import DatabaseConnector
from sqlalchemy import select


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


    @classmethod
    async def add_to_cart(
        cls, customer_or_cart: int | Customer | Cart, product_id: int, quantity: int = 1
    ) -> Cart | None:
        
        cart: Cart
        if isinstance(customer_or_cart, Cart):
                cart = customer_or_cart

        elif isinstance(customer_or_cart, Customer):
            cart = customer_or_cart.cart

        async with DatabaseConnector.get_async_session() as session:
            if not cart and not(
                cart := (
                    await session.execute(
                        select(Cart).where(Cart.id == customer_or_cart)
                    )
                ).scalar_one_or_none()
            ): return None

            if existing_item := next(
                (item for item in cart.product_list if item.product_id == product_id),
                None,
            ):
                existing_item.quantity += quantity

            else:
                cart_item = CartProduct(cart_id=cart.id, product_id=product_id, quantity=quantity)
                session.add(cart_item)

            await session.commit()
            await session.refresh(cart)
            return cart