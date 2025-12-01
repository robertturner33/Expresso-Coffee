from fastapi import APIRouter, status
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdate
from ..services.gift_cards import gift_card_service


gift_card_router = APIRouter(prefix="/giftcards", tags=["Gift Cards"])


@gift_card_router.post(
    "", response_model=GiftCardRead, status_code=status.HTTP_201_CREATED
)
async def create(gift_card: GiftCardCreate):
    """Create a new gift card.

    Args:
        gift_card (GiftCardCreate): The gift card data.

    Returns:
        GiftCardRead: The created gift card.
    """
    return await gift_card_service.create(gift_card)


@gift_card_router.get(
    "/{id}", response_model=GiftCardRead, status_code=status.HTTP_200_OK
)
async def get_by_id(id: int):
    """Retrieve a gift card by ID.

    Args:
        id (int): The ID of the gift card to retrieve.

    Returns:
        GiftCardRead: The gift card.
    """
    return await gift_card_service.get(id)


@gift_card_router.get("/", response_model=GiftCardRead, status_code=status.HTTP_200_OK)
async def get_by_code(code: str):
    """Retrieve a gift card by code.

    Args:
        code (str): The code of the gift card to retrieve.
            Must be in format XXXX-XXXX-XXXX-XXXX.

    Returns:
        GiftCardRead: The gift card.
    """
    return await gift_card_service.get(code)


@gift_card_router.patch(
    "/{id}", response_model=GiftCardRead, status_code=status.HTTP_200_OK
)
async def update(id: int, gift_card: GiftCardUpdate):
    """Partially update an existing gift card.

    Args:
        id (int): The ID of the gift card to update.
        gift_card (GiftCardUpdate): The gift card data to update.
            Only include fields you want to change.

    Returns:
        GiftCardRead: The updated gift card.
    """
    return await gift_card_service.update(id, gift_card)
