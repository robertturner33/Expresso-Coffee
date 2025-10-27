from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.domains.customers.schemas import CustomerCreate, CustomerRead
from .db import get_session
from app.domains.customers.repository import CustomerRepository
from app.domains.customers.service import CustomerService

router = APIRouter(prefix="/customers", tags=["customers"])


async def get_service(session: AsyncSession = Depends(get_session)) -> CustomerService:
    repo = CustomerRepository(session)
    return CustomerService(repo)


@router.post("/", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
async def create_customer(
    payload: CustomerCreate, service: CustomerService = Depends(get_service)
):
    try:
        customer = await service.create_customer(payload)
        return customer
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    

