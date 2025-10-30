from fastapi import APIRouter
from .products import router as products_router

root_router = APIRouter()
root_router.include_router(products_router)