from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from .gc_schemas import GCCreate, GCbase
from .gc_repository import GCRepository
from .gc_db import get_session

router = APIRouter(prefix="/giftcards", tags=["giftcards"])


@router.post("/", response_model=GCbase, status_code=status.HTTP_201_CREATED)
async def create_gc(promo: GCCreate, session: AsyncSession = Depends(get_session)):
    """
    Create a gift card..
    """
    repo = GCRepository(session)
    try:
        new_promo = await repo.create(promo)
        return new_promo
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
