from ..repositories.customers import CustomersRepository
from ..schemas.customers import (
    CustomerCreateSchema,
    CustomerReadSchema,
    CustomerUpdateSchema,
    CustomerCartReadSchema,
    CustomerCartUpdateSchema,
)
from ..exceptions import NotFoundError
from ..validators import name_validator, email_validator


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
        return CustomerReadSchema.model_validate(customer)

    @classmethod
    async def add_to_cart(
        cls, customer_id: int, cart_item_object: CustomerCartUpdateSchema
    ) -> CustomerCartReadSchema:
        cart = await CustomersRepository.add_to_cart(
            customer_id, **cart_item_object.model_dump()
        )
        if not cart:
            raise NotFoundError(f"Customer with id {customer_id}")
        return CustomerCartReadSchema.model_validate(cart)

    @classmethod
    async def update(
        cls, customer_id: int, update_obj: CustomerUpdateSchema
    ) -> CustomerReadSchema:
        customer = await CustomersRepository().update(
            customer_id, **update_obj.model_dump()
        )
        if not customer:
            raise NotFoundError(f"Customer with id {customer_id}")
        cart = cls._normalize_cart_items(customer.cart)
        return CustomerReadSchema.model_validate({**customer.__dict__, "cart": cart})
    
