from fastapi import APIRouter
from .promo_code import promo_code_router
from .products import router as products_router
from .purchases import router as purchases_router
from .drinks import router as drinks_router

root_router = APIRouter()

root_router.include_router(promo_code_router)
root_router.include_router(products_router)
root_router.include_router(purchases_router)
root_router.include_router(drinks_router)
