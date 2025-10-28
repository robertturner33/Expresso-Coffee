from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from .domains.customers.customer_schemas import CustomerCreate, CustomerRead
from .db import get_session
from .domains.customers.customer_repository import CustomerRepository
from .domains.customers.customer_service import CustomerService

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("/", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_customer(
    entry: CustomerCreate, session: AsyncSession = Depends(get_session)
):
    repo = CustomerRepository(session)
    try:
        new_customer = await repo.create(entry)
        return new_customer
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
