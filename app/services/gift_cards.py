from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead


class GiftCardService:
    async def create(self, create_data: GiftCardCreate) -> GiftCardRead:
        gift_card = await gift_card_repository.create(**create_data.model_dump())
        return GiftCardRead.model_validate(gift_card)


gift_card_service = GiftCardService()
