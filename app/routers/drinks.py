from fastapi import APIRouter
from ..schemas.drinks import DrinkCreateSchema, DrinkReadSchema
from ..services.drinks import DrinksService

router = APIRouter(prefix="/drinks", tags=["Drinks"])


@router.post("", status_code=201, response_model=DrinkReadSchema)
async def create_drink(drink: DrinkCreateSchema) -> DrinkReadSchema:
    return await DrinksService.create(drink)


