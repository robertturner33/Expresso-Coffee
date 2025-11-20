from typing import AsyncGenerator
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..schemas.ingredients import IngredientCreate, IngredientRead
from ..services.ingredients import IngredientService
from ..db import database_connector


async def get_db_session() -> AsyncGenerator:
    """Dependency for getting a database session."""
    async with database_connector.get_async_session() as session:
        yield session


async def get_ingredient_service(
    db: AsyncSession = Depends(get_db_session),
) -> IngredientService:
    return IngredientService(db)


router = APIRouter(prefix="/ingredients", tags=["ingredients"])


@router.post("", response_model=IngredientRead, status_code=status.HTTP_201_CREATED)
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
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
