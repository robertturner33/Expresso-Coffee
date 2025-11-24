from fastapi import APIRouter, status
from ..schemas.ingredients import IngredientCreate, IngredientRead
from ..services.ingredients import ingredient_service

router = APIRouter(prefix="/ingredients", tags=["ingredients"])


@router.post("", response_model=IngredientRead, status_code=status.HTTP_201_CREATED)
async def create_ingredient(ingredient: IngredientCreate):
    """Create a new ingredient."""
    return await ingredient_service.create_ingredient(ingredient)
