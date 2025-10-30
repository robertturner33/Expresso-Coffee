from ..repository.customer import CustomerRepository
from ..schemas.customer import CustomerCreate, CustomerRead


class CustomerService:
    async def create_customer(self, payload: CustomerCreate) -> CustomerRead:
        customer = await CustomerRepository.create(**payload.model_dump())
        return CustomerRead.model_validate(customer)


customer_service = CustomerService()
