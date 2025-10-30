
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from ..schemas.ingredients import IngredientCreate, IngredientRead
from ..service.ingredients import IngredientService
from ..db import get_db

router = APIRouter(prefix="/ingredients", tags=["ingredients"])


# Dependency to get async service
async def get_ingredient_service(db: AsyncSession = Depends(get_db)) -> IngredientService:
    return IngredientService(db)


@router.post("/", response_model=IngredientRead)
async def create_ingredient(
    ingredient: IngredientCreate,
    service: IngredientService = Depends(get_ingredient_service),
):
    """
    Create a new ingredient. Raises 400 if ingredient already exists.
    """
    try:
        return await service.create_ingredient(ingredient)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

