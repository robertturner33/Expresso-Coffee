from fastapi import APIRouter
from ..routers.promo_code import promo_code_router

root_router = APIRouter()

root_router.include_router(promo_code_router)