from fastapi import APIRouter, HTTPException, status
from app.schemas.drinks import DrinkCreate, DrinkRead
from app.service.drinks import drinks_service
from app.exceptions import BadRequest

router = APIRouter(prefix="/drinks", tags=["drinks"])


@router.post("", response_model=DrinkRead, status_code=status.HTTP_201_CREATED)
async def create_drink(drink: DrinkCreate) -> DrinkRead:
    try:
        return await drinks_service.create_drink(drink.model_dump())
    except BadRequest as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error")
