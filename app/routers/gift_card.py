from fastapi import APIRouter, status, Body, HTTPException
from pydantic import ValidationError
from ..schemas.gift_card import Gift_Card_Create, Gift_Card_Read
from ..service.gift_card import gift_card_service


gift_card_router = APIRouter(prefix="/giftcards", tags=["giftcards"])


@gift_card_router.post("", response_model=Gift_Card_Read, status_code=status.HTTP_201_CREATED)
async def create_gift_card(payload: dict = Body(...)):
    """Create a new gift card using manual validation.

    The endpoint validates the incoming payload using the Pydantic
    `Gift_Card_Create` model so we can convert validation errors to
    HTTP 400 responses. On success the validated model is passed to the
    service layer which persists the new gift card.
    """
    try:
        gift_card = Gift_Card_Create.model_validate(payload)
    except ValidationError as exc:
        first = exc.errors()[0]
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=first.get("msg", "Invalid input"))

    try:
        return await gift_card_service.create(gift_card)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
