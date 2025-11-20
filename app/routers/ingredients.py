from typing import AsyncGenerator
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..schemas.ingredients import IngredientCreate, IngredientRead
from ..services.ingredients import ingredient_service
from ..db import database_connector 


router = APIRouter(prefix="/ingredients", tags=["ingredients"])

@router.post("", response_model=IngredientRead, status_code=status.HTTP_201_CREATED)
async def create_ingredient(
    ingredient: IngredientCreate,
):
    """
    Create a new ingredient. Raises 400 if ingredient already exists.
    """
    try:
        return await ingredient_service.create_ingredient(ingredient)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))