"""Products service module."""
from ..repositories.products import products_repository
from ..schemas.products import ProductCreateSchema, ProductReadSchema


class ProductService:

    async def create_product(self, payload: ProductCreateSchema) -> ProductReadSchema:
        product = await products_repository.create_product(payload.model_dump())
        return ProductReadSchema.model_validate(product)
    
products_service = ProductService()