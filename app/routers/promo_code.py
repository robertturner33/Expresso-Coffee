from fastapi import APIRouter, status, HTTPException, Body
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..service.promo_code import promo_code_service
from pydantic import ValidationError

promo_code_router = APIRouter(prefix="/promos", tags=["promos"])


@promo_code_router.post(
    "", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED
)
async def create_promo(promo: dict = Body()):
    """Create a new promo code using validation.
    Args:
        promo (dict): The promo code data.
    Returns:
        PromoCodeRead: The created promo code."""
    try:
        promo_code_data = PromoCreate.model_validate(promo)
        return await promo_code_service.create_promo(promo_code_data)
    except ValidationError as e:
        messages = [err["msg"] for err in e.errors()]
        raise HTTPException(status_code=400, detail=messages or ["Invalid input"])
