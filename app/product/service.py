from math import e
from typing import Any
from app.product.repository import ProductRepository, get_product_repository 
from app.product.schema import ProductCreate, ProductView
from app.product.model import Product
from fastapi import Depends, HTTPException, status

class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    async def create_product(self, product_data: ProductCreate) -> ProductView:
        data_dict = product_data.model_dump()

        if "allergen_list" in data_dict and data_dict["allergen_list"] is not None:
            data_dict["allergen_list"] = ",".join(data_dict["allergen_list"])

        product_obj = Product(**data_dict)

        try:
            created_product = await self.repository.create_product(product_obj)
            return ProductView.model_validate(created_product)
        except Exception as e:
            print(f"Error creating product: {e}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product creation failed. Check input data.",
            )


def get_product_service(repository: ProductRepository = Depends(get_product_repository)) -> ProductService:
    """Provides a fully initialized ProductService."""
    return ProductService(repository=repository)
