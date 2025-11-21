from fastapi import APIRouter, HTTPException, status
from app.schemas.drinks import DrinkCreate, DrinkRead, DrinkUpdateIngredients
from app.services.drinks import drinks_service
from app.exceptions import BadRequest, UnprocessableEntity, NotFound

router = APIRouter(prefix="/drinks", tags=["drinks"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_drink(drink: DrinkCreate):
    try:
        return await drinks_service.create_drink(drink.model_dump())
    except BadRequest as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except UnprocessableEntity as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))


@router.patch("/{drink_id}/ingredients", status_code=status.HTTP_200_OK)
async def update_drink_ingredients(drink_id: int, payload: DrinkUpdateIngredients):
    """
    Update the ingredients list for an existing drink.
    
    Args:
        drink_id: The ID of the drink to update
        payload: The new ingredients list with id, amount, and unit for each ingredient
        
    Returns:
        The updated drink with the new ingredients list
        
    Raises:
        404: Drink not found
        400: Invalid ingredient IDs
        422: Validation errors in payload
    """
    try:
        return await drinks_service.update_drink_ingredients(drink_id, payload.model_dump())
    except NotFound as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except BadRequest as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except UnprocessableEntity as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))

