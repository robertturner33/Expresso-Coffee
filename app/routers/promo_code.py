from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from ..schemas.promo_code import PromoCreate, PromoCodeRead
from ..service.promo_code import promo_code_service


promo_code_router = APIRouter(prefix="/promos", tags=["promos"])

@promo_code_router.post("", response_model=PromoCodeRead, status_code=status.HTTP_201_CREATED)
async def create_promo(promo: PromoCreate):
    """Creates a new promo code.

    Validates the incoming `promo` payload (Pydantic will raise
    `ValidationError` for schema issues). On successful creation the
    created promo is returned as `PromoCodeRead` and the response uses
    HTTP 201 Created.

    Args:
        promo (PromoCreate): Promo creation payload.

    Returns:
        PromoCodeRead | JSONResponse: The created promo on success or a
        JSONResponse with HTTP 400 if a validation error occurs.

    Notes:
        - Pydantic validation errors are captured and the first error
          message is returned in a 400 response to the client.
    """
    try:
        return await promo_code_service.create_promo(promo)
    except ValidationError as exc:
        first_error = exc.errors()[0]
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"detail": first_error["msg"]})


    
