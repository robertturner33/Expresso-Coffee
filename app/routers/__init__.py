from fastapi import APIRouter
<<<<<<< HEAD
from .ingredients import router as ingredients_router

root_router = APIRouter()
root_router.include_router(ingredients_router)
=======
from ..routers.promo_code import promo_code_router
from .products import router as products_router
from .purchases import router as purchases_router
from .customer import router as customer_router

root_router = APIRouter()

root_router.include_router(promo_code_router)
root_router.include_router(products_router)
root_router.include_router(purchases_router)
root_router.include_router(customer_router)
>>>>>>> d02366fd86b1371d139b205bc0326107af46145d
