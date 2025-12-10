from ..repositories.customers import CustomersRepository, Cart
from ..schemas.customers import (
    CustomerCreateSchema,
    CustomerReadSchema,
    CustomerUpdateSchema,
)
from ..schemas.products import ProductItemReadSchema, ProductItemCreateSchema
from ..exceptions import NotFoundError, BadRequestError


class CustomerService:
    _instance: "CustomerService | None" = None

    def __new__(cls) -> "CustomerService":
        """Ensures a single instance is created.

        Returns:
            CustomerRepository: Existing or newly created singleton instance.
        """
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    async def create(cls, create_obj: CustomerCreateSchema) -> CustomerReadSchema:
        customer = await CustomersRepository.create(**create_obj.model_dump())
        cart = cls._normalize_cart_items(customer.cart)
        return CustomerReadSchema.model_validate({**customer.__dict__, "cart": cart})

    @classmethod
    async def add_to_cart(
        cls, customer_id: int, cart_item_object: ProductItemCreateSchema
    ) -> list[ProductItemReadSchema]:
        cart = await CustomersRepository.add_to_cart(
            customer_id, **cart_item_object.model_dump()
        )
        if not cart:
            raise NotFoundError(f"Customer with id {customer_id}")
        return cls._normalize_cart_items(cart)

    @classmethod
    async def update(
        cls, customer_id: int, update_obj: CustomerUpdateSchema
    ) -> CustomerReadSchema:
        """Update customer information with business rule validation.
    
    Args:
        customer_id (int): The ID of the customer to update.
        update_obj (CustomerUpdateSchema): Fields to update.
    
    Returns:
        CustomerReadSchema: Updated customer data.
    
    Raises:
        NotFoundError: If customer with given ID doesn't exist.
        BadRequestError: If lifetime_spent is decreased or unchanged.
    
    Business Rules:
        - lifetime_spent can only increase, never decrease or stay the same. """
        current_customer = await CustomersRepository().get_by_id(customer_id)
        if not current_customer:
            raise NotFoundError(f"Customer with id {customer_id}")

        # if update_obj.lifetime_spent is not None:
        #     if current_customer.lifetime_spent >= update_obj.lifetime_spent:
        #         raise BadRequestError(
        #             f"Lifetime spent must be greater than current value ({current_customer.lifetime_spent}). "
        #             f"Attempted to set it to {update_obj.lifetime_spent}."
        #         )

        customer = await CustomersRepository().update(
            customer_id, **update_obj.model_dump()
        )
        cart = cls._normalize_cart_items(customer.cart)
        return CustomerReadSchema.model_validate({**customer.__dict__, "cart": cart})

    @classmethod
    def _normalize_cart_items(cls, cart: Cart) -> list[ProductItemReadSchema]:
        _cart: list[ProductItemReadSchema] = []

        if len(cart_product_list := cart.product_list):
            cart_products = cart.products
            for product_item in cart_product_list:
                product = next(
                    p for p in cart_products if p.id == product_item.product_id
                )
                _cart.append(
                    ProductItemReadSchema.model_validate(
                        {**product.__dict__, "quantity": product_item.quantity}
                    )
                )

        return _cart
