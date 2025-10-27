from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from Promo_code import schemas, models
from Promo_code.db import get_session
from Promo_code.repository import PromoRepository

router = APIRouter(
    prefix="/promos",
    tags=["Promos"]
)

@router.post("/", response_model=schemas.Promobase, status_code=status.HTTP_201_CREATED)
async def create_promo(promo: schemas.PromoCreate, session: AsyncSession = Depends(get_session)):
    """
    Create a new promo code.
    """
    repo = PromoRepository(session)
    try:
        new_promo = await repo.create(promo)
        return new_promo
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
