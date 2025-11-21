from ..repositories.gift_cards import gift_card_repository
from ..schemas.gift_cards import Gift_Card_Create, Gift_Card_Read, Gift_Card_Update


class Gift_Card_Service:
    async def create(self, create_data: Gift_Card_Create) -> Gift_Card_Read:
        gift_card = await gift_card_repository.create(**create_data.model_dump())
        return Gift_Card_Read.model_validate(gift_card)

    async def update(self, id: int, update_data: Gift_Card_Update) -> Gift_Card_Read:
        # Filter out None values in service layer
        update_dict = {k: v for k, v in update_data.model_dump().items() if v is not None}
        gift_card = await gift_card_repository.update(id, **update_dict)
        return Gift_Card_Read.model_validate(gift_card)


gift_card_service = Gift_Card_Service()
gift_card_update = gift_card_service.update
