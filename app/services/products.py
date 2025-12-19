from ..repositories.products import ProductRepository
from ..schemas.products import ProductCreateSchema, ProductReadSchema

class ProductService:
    """Service layer for Product use cases."""
    @classmethod
    async def create(cls, payload: ProductCreateSchema) -> ProductReadSchema:
        product = await ProductRepository.create(**payload.model_dump())
        return ProductReadSchema.model_validate(product)

   