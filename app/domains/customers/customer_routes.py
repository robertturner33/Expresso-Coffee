from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.domains.customers.customer_schemas import CustomerCreate, CustomerRead
from app.db import get_session
from app.domains.customers.customer_repository import CustomerRepository
from app.domains.customers.customer_service import CustomerService

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("/", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_customer(
    entry: CustomerCreate, session: AsyncSession = Depends(get_session)
):
    repo = CustomerRepository(session)
    try:
        new_customer = await repo.create(entry)
        new_customer.lifetime_spent = float(f"{new_customer.lifetime_spent:.2f}")
        return new_customer
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
