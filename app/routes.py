from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from .domains.create_vendor.vendor_schemas import VendorCreate, VendorRead
from .db import get_session
from .domains.create_vendor.vendor_service import VendorService

router = APIRouter(prefix="/vendors", tags=["vendors"])


async def get_service(session: AsyncSession = Depends(get_session)) -> VendorService:
    return VendorService(session)


@router.post("/", response_model=VendorRead, status_code=status.HTTP_201_CREATED)
async def create_vendor(
    payload: VendorCreate, service: VendorService = Depends(get_service)
):
    try:
        vendor = await service.create_vendor(payload)
        return VendorRead.model_validate(vendor)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
