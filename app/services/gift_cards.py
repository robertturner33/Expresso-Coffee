from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import GiftCardCreate, GiftCardRead, GiftCardUpdate


class GiftCardService:
    async def create(self, create_data: GiftCardCreate) -> GiftCardRead:
        gift_card = await gift_card_repository.create(**create_data.model_dump())
        return GiftCardRead.model_validate(gift_card)

    async def update(self, id: int, update_data: GiftCardUpdate) -> GiftCardRead:
        update_dict = {
            k: v for k, v in update_data.model_dump().items() if v is not None
        }
        gift_card = await gift_card_repository.update(id, **update_dict)
        return GiftCardRead.model_validate(gift_card)


gift_card_service = GiftCardService()
