# app/domains/ingredients/routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.domains.ingredients.schemas import IngredientCreate, IngredientRead
from app.domains.ingredients.service import IngredientService
from app.db import get_db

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


@router.get("/", response_model=List[IngredientRead])
async def list_ingredients(service: IngredientService = Depends(get_ingredient_service)):
    """
    List all ingredients.
    """
    return await service.list_ingredients()


@router.get("/{ingredient_id}", response_model=IngredientRead)
async def get_ingredient(
    ingredient_id: int,
    service: IngredientService = Depends(get_ingredient_service),
):
    """
    Get a single ingredient by its ID. Raises 404 if not found.
    """
    try:
        return await service.get_ingredient(ingredient_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
