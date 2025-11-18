from fastapi import APIRouter, HTTPException, status
from app.schemas.drinks import DrinkCreate, DrinkRead
from app.services.drinks import drinks_service
from app.exceptions import BadRequest, UnprocessableEntity

router = APIRouter(prefix="/drinks", tags=["drinks"])


@router.post("", response_model=DrinkRead, status_code=status.HTTP_201_CREATED)
async def create_drink(drink: DrinkCreate) -> DrinkRead:
    try:
        return await drinks_service.create_drink(drink.model_dump())
    except BadRequest as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except UnprocessableEntity as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e))

