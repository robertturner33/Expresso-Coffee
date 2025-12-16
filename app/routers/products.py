from fastapi import APIRouter
from ..schemas.products import ProductCreateSchema, ProductReadSchema
from ..services.products import ProductService

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("", response_model=ProductReadSchema, status_code=201)
async def create_product(payload: ProductCreateSchema):
    return await ProductService.create(payload)
