from fastapi import APIRouter
from .drinks import router as drinks_router
from ..routers.promo_code import promo_code_router
from .products import router as products_router
from ..routers.gift_card import gift_card_router
from .purchases import router as purchases_router
from .customer import router as customer_router
from .ingredients import router as ingredients_router
from .vendor import router as vendor_router

root_router = APIRouter()

root_router.include_router(promo_code_router)
root_router.include_router(products_router)
root_router.include_router(gift_card_router)
root_router.include_router(purchases_router)
root_router.include_router(customer_router)
root_router.include_router(ingredients_router)
root_router.include_router(drinks_router)
root_router.include_router(vendor_router)
