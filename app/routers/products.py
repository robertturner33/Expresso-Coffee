from fastapi import APIRouter, Depends, HTTPException, status
from ..schemas.products import ProductCreate, ProductRead
from ..service.products import products_service

router = APIRouter(prefix="/products", tags=["products"])


@router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
async def create_product(payload: ProductCreate):
        return await products_service.create_product(payload)
        
