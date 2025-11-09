from fastapi import APIRouter, status
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..service.promo_code import promo_code_service

promo_code_router = APIRouter(prefix="/promos", tags=["promos"])


@promo_code_router.post(
    "", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED
)
async def create_promo(
    promo: PromoCreate,
):
    """
    Create a new promo code.
    """
    return await promo_code_service.create(promo)     
