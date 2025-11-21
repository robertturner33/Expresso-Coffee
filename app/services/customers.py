from ..repositories.customers import customer_repository
from ..schemas.customer import CustomerCreate, CustomerRead, CustomerUpdate


class CustomerService:
    async def create_customer(self, payload: CustomerCreate) -> CustomerRead:
        # Force lifetime_spent to start at 0.00 regardless of client input
        customer = await customer_repository.create_customer(**payload.model_dump(), lifetime_spent=0.00)
        return CustomerRead.model_validate(customer)

    async def update_customer(self, customer_id: int, payload: CustomerUpdate) -> CustomerRead:
        # Filter out None values to only update fields that are provided
        update_data = payload.model_dump(exclude_unset=True, exclude_none=True)
        
        # Ensure lifetime_spent is never in the update data
        update_data.pop('lifetime_spent', None)
        
        customer = await customer_repository.update_customer(customer_id, **update_data)
        return CustomerRead.model_validate(customer)

    async def get_customer(self, customer_id: int) -> CustomerRead:
        customer = await customer_repository.get_customer_by_id(customer_id)
        return CustomerRead.model_validate(customer)

    async def list_customers(self) -> list[CustomerRead]:
        customers = await customer_repository.list_customers()
        return [CustomerRead.model_validate(c) for c in customers]


customer_service = CustomerService()
