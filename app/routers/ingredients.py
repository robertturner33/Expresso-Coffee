from fastapi import APIRouter
from ..schemas.ingredients import IngredientCreate, IngredientReadSchema
from ..services.ingredients import IngredientService

router = APIRouter(prefix="/ingredients", tags=["ingredients"])


@router.post("", response_model=IngredientReadSchema, status_code=201)
async def create_ingredient(ingredient: IngredientCreate):
    """Create a new ingredient."""
    return await IngredientService.create(ingredient)
