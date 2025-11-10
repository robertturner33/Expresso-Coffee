from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..service.promo_code import promo_code_service
from pydantic import ValidationError

promo_code_router = APIRouter(prefix="/promos", tags=["promos"])


@promo_code_router.post(
    "", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED
)
async def create_promo(
    promo: dict = Body()
):
    """Create a new promo code using validation.
    Args:
        promo (dict): The promo code data.
    Returns:
        PromoCodeRead: The created promo code."""
    try:
        promo_card = PromoCreate.model_validate(promo)
    except ValidationError as exc:
        first = exc.errors()[0]
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=first.get("msg", "Invalid input"),
        )   
    try:
        return await promo_code_service.create_promo(promo_card)  
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )   



    
