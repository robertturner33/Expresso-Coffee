from fastapi import APIRouter
from ..schemas.ingredients import IngredientCreate, IngredientRead
from ..services.ingredients import ingredient_service

router = APIRouter(prefix="/ingredients", tags=["ingredients"])


@router.post("", response_model=IngredientRead, status_code=201)
async def create_ingredient(ingredient: IngredientCreate):
    """Create a new ingredient."""
    return await ingredient_service.create_ingredient(ingredient)
