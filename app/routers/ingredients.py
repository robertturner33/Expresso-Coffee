from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.ingredients import IngredientCreate, IngredientRead
from app.service.ingredients import IngredientService


router = APIRouter(prefix="/ingredients", tags=["ingredients"])


@router.post("", response_model=IngredientRead, status_code=status.HTTP_201_CREATED)
async def create_product(payload: IngredientCreate):
        return IngredientService