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
        """Update customer information.
    
        Args:
            customer_id (int): The ID of the customer to update.
            update_obj (CustomerUpdateSchema): Fields to update.
    
        Returns:
            CustomerReadSchema: Updated customer data.
    
        Raises:
            NotFoundError: If customer with given ID doesn't exist.
        """
        customer = await CustomersRepository().update(
            customer_id, **update_obj.model_dump()
        )
        if not customer:
            raise NotFoundError(f"Customer with id {customer_id}")
        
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

    @classmethod
    async def update_customer_name(
        cls,
        customer_id: int,
        first_name: str | None = None,
        last_name: str | None = None,
    ) -> CustomerReadSchema:
        """Patch/update the customer's first and/or last name.

        At least one of first_name or last_name must be provided.
        Validates the names, calls the repository to update them,
        and returns the validated CustomerReadSchema including normalized cart.
        """
        if first_name is None and last_name is None:
            raise BadRequestError(
                message="At least one of 'first_name' or 'last_name' is required"
            )

        validated_first_name = None
        validated_last_name = None

        if first_name is not None:
            try:
                validated_first_name = name_validator(first_name, max_len=50)
            except Exception as e:
                raise UnprocessableEntityError(str(e))

        if last_name is not None:
            try:
                validated_last_name = name_validator(last_name, max_len=50)
            except Exception as e:
                raise UnprocessableEntityError(str(e))

        try:
            customer = await CustomersRepository().update_name(
                customer_id, validated_first_name, validated_last_name
            )
        except IntegrityError as e:
            raise UnprocessableEntityError(str(e))

        if not customer:
            raise NotFoundError(f"Customer with id {customer_id}")

        cart = cls._normalize_cart_items(customer.cart)
        return CustomerReadSchema.model_validate({**customer.__dict__, "cart": cart})

    @classmethod
    async def update_customer_email(
        cls, customer_id: int, email: str | None
    ) -> CustomerReadSchema:
        """Patch/update the customer's email.

        Validates the email, calls the repository to update the email,
        and returns the validated CustomerReadSchema including normalized cart.
        """
        if email is None:
            raise BadRequestError(message="'email' is required")

        try:
            validated_email = email_validator(email)
        except Exception as e:
            raise UnprocessableEntityError(str(e))

        try:
            customer = await CustomersRepository().update(
                customer_id, email=validated_email
            )
        except (IntegrityError, pg_errors.UniqueViolation) as e:
            raise UnprocessableEntityError(str(e))
        except Exception as e:
            msg = str(e)
            lower = msg.lower()
            if any(k in lower for k in ("unique", "duplicate", "already exists", "uniqueconstraint")):
                raise UnprocessableEntityError(msg)
            raise

        if not customer:
            raise NotFoundError(f"Customer with id {customer_id}")

        cart = cls._normalize_cart_items(customer.cart)
        return CustomerReadSchema.model_validate({**customer.__dict__, "cart": cart})
