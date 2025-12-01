from fastapi import APIRouter, status, Depends
from ..schemas.promo_code import PromoCreate, PromoCodeRead, PromoCodeGetSchema
from ..services.promo_codes import promo_code_service

promo_code_router = APIRouter(prefix="/promos", tags=["promos"])


@promo_code_router.post(
    "", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED
)
async def create(promo: PromoCreate):
    """Create a new promo code.

    Args:
        promo (PromoCreate): The promo code data.

    Returns:
        PromoCodeRead: The created promo code.
    """
    return await promo_code_service.create_promo(promo)


@promo_code_router.get("/", response_model=PromoCodeRead, status_code=status.HTTP_200_OK)
async def get(params: PromoCodeGetSchema = Depends()):
    """Retrieve a promo code by ID or name.

    Args:
        params (PromoCodeGetSchema): Query parameters containing either id or name.

    Returns:
        PromoCodeRead: The promo code.
    """
    return await promo_code_service.get_with_params(params)


@promo_code_router.get("/{id}", response_model=PromoCodeRead, status_code=status.HTTP_200_OK)
async def get_by_id(id: int):
    """Retrieve a promo code by ID.
    Args:
        id (int): The ID of the promo code to retrieve.
    Returns:
        PromoCodeRead: The promo code.
    """
    return await promo_code_service.get_by_id(id)
