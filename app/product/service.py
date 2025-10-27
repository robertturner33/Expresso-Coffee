from app.product.repository import ProductRepository, get_product_repository 
from app.product.schema import ProductCreate, ProductView
from app.product.model import Product
from fastapi import Depends

class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    async def create_product(self, product_data: ProductCreate) -> ProductView:
        product_obj = Product(**product_data.model_dump(exclude_none=True))
        orm_result = await self.repository.create_product(product_obj)
        return ProductView.model_validate(orm_result)


def get_product_service(repository: ProductRepository = Depends(get_product_repository)) -> ProductService:
    """Provides a fully initialized ProductService."""
    return ProductService(repository=repository)
