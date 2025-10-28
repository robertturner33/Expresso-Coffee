# app/product/router.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.product.schema import ProductCreate, ProductView
from app.product.service import ProductService, get_product_service

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("",response_model=ProductView, status_code=status.HTTP_201_CREATED, summary="Create a New Product")
async def create_product_route(product_data: ProductCreate,product_service: ProductService = Depends(get_product_service)) -> ProductView:
    """
    Create a new product via the service layer.
    """
    try:
        new_product = await product_service.create_product(product_data)
        return new_product

    except IntegrityError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Product already exists or related key is invalid.",) from e

    except HTTPException:
        raise

    except Exception as e:
        print(f"Unexpected error during product creation: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An unexpected server error occurred.",) from e
