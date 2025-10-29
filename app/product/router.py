from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.product.schema import ProductCreate, ProductOut
from app.product.service import ProductService

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def create_product(payload: ProductCreate, session: AsyncSession = Depends(get_session)):
    try:
        svc = ProductService(session)     
        product = await svc.create(payload)
        return product
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {e}")
