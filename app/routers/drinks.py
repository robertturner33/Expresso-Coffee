from fastapi import APIRouter
from ..schemas.drinks import DrinkCreate, DrinkRead, DrinkUpdateIngredients
from ..services.drinks import drinks_service

router = APIRouter(prefix="/drinks", tags=["drinks"])


@router.post("", status_code=201)
async def create_drink(drink: DrinkCreate):
    return await drinks_service.create(drink)


@router.patch("/{drink_id}/ingredients", status_code=200)
async def update_drink_ingredients(drink_id: int, payload: DrinkUpdateIngredients):
    return await drinks_service.update_drink_ingredients(drink_id, payload)

