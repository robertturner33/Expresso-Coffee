from ..repositories.products import products_repository
from ..schemas.products import ProductCreate, ProductRead


class ProductService:

    async def create_product(self, payload: ProductCreate) -> ProductRead:
        product = await products_repository.create_product(payload.model_dump())
        return ProductRead.model_validate(product)
    
products_service = ProductService()
