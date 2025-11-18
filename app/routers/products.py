from fastapi import APIRouter
from ..schemas.products import ProductCreateSchema, ProductReadSchema
from ..services.products import products_service

router = APIRouter(prefix="/products", tags=["products"])

@router.post("", response_model=ProductReadSchema, status_code=201)
async def create_product(payload: ProductCreateSchema):
        return await products_service.create_product(payload)
        
