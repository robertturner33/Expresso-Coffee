from fastapi import APIRouter, status, HTTPException
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..service.promo_code import promo_code_service

promo_code_router = APIRouter(prefix="/promos", tags=["promos"])


@promo_code_router.post(
    "", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED
)
async def create_promo(promo: PromoCreate,):
    """
    Create a new promo code.
    """
    try:
        return await promo_code_service.create(promo)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    
