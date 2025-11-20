from fastapi import APIRouter, HTTPException, status
from ..schemas.ingredients import IngredientCreate, IngredientRead
from ..services.ingredients import ingredient_service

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
        # Repository/service raise ValueError for domain errors; map to 400
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
