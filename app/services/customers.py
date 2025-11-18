from ..repositories.customers import customer_repository
from ..schemas.customer import CustomerCreate, CustomerRead


class CustomerService:
    async def create_customer(self, payload: CustomerCreate) -> CustomerRead:
        customer = await customer_repository.create_customer(**payload.model_dump())
        return CustomerRead.model_validate(customer)


customer_service = CustomerService()
