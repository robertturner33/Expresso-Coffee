from fastapi import APIRouter,status
from ..schemas.products import ProductCreate, ProductRead
from ..services.products import products_service

router = APIRouter(prefix="/products", tags=["products"])


@router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
async def create_product(payload: ProductCreate):
        return await products_service.create_product(payload)
        
