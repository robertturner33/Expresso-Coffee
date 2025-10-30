from fastapi import APIRouter
from ..routers.promo_code import promo_code_router
from .products import router as products_router
from ..routers.gift_card import gift_card_router

root_router = APIRouter()

root_router.include_router(promo_code_router)
root_router.include_router(products_router)
root_router.include_router(gift_card_router)
