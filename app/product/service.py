from app.product.repository import products_repository
from app.product.schema import ProductCreate, ProductView


def create_product(self, product: ProductCreate):
        """Create new product."""
        created = products_repository.create_product(product.model_dump())
        return ProductView.model_validate(created)

