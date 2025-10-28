from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from .promo_schemas import PromoCreate, Promobase
from .promo_repository import PromoRepository
from .promo_db import get_session

router = APIRouter(prefix="/promos", tags=["promos"])


@router.post("/", response_model=Promobase, status_code=status.HTTP_201_CREATED)
async def create_promo(
    promo: PromoCreate, session: AsyncSession = Depends(get_session)
):
    """
    Create a new promo code.
    """
    repo = PromoRepository(session)
    try:
        new_promo = await repo.create(promo)
        return new_promo
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
