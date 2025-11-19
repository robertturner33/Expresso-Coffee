from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import Gift_Card_Create, Gift_Card_Read


class GiftCardService:
    async def create(self, create_data: Gift_Card_Create) -> Gift_Card_Read:
        gift_card = await gift_card_repository.create(**create_data.model_dump())
        return Gift_Card_Read.model_validate(gift_card)

    async def update(self, id: int, update_data: Gift_Card_Create) -> Gift_Card_Read:
        gift_card = await gift_card_repository.update(id, **update_data.model_dump())
        return Gift_Card_Read.model_validate(gift_card)


gift_card_service = GiftCardService()
gift_card_update = gift_card_service.update
