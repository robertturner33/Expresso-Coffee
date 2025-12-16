from ..exceptions import NotFoundError
from ..repositories.purchases import PurchaseRepository
from ..schemas.purchases import (
    PurchaseCreateSchema,
    PurchaseReadSchema,
    PurchaseGetParamsSchema,
    PurchaseUpdateSchema,
)

class PurchaseService:
    """Service layer for Purchase use cases."""

    _instance: "PurchaseService | None" = None

    def __new__(cls) -> "PurchaseService":
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    async def create(cls, payload: PurchaseCreateSchema) -> PurchaseReadSchema:
        purchase = await PurchaseRepository.create(**payload.model_dump())
        return PurchaseReadSchema.model_validate(purchase)
    
    @classmethod
    async def get_by_id(cls, id: int) -> PurchaseReadSchema:
        purchase = await PurchaseRepository.get(id)
        if purchase is None:
            raise NotFoundError(f"Purchase with id '{id}'")
        return PurchaseReadSchema.model_validate(purchase)

    @classmethod
    async def bulk_get(cls, params: PurchaseGetParamsSchema | None ) -> list[PurchaseReadSchema]:
        """
        Retrieve all purchases, optionally filtered by filters.
        Args:
            gift_card_code (str | None): If provided, filters purchases associated with the given gift card code.
        Returns:
            list[PurchaseReadSchema]: A list of Purchase instances matching the criteria.
        """
        _params = (
            params.model_dump(exclude_unset=True, exclude_none=True) if params else {}
        )
        return [
            PurchaseReadSchema.model_validate(purchase) 
            for purchase in 
            await PurchaseRepository.bulk_get(**_params)
        ]
    
    @classmethod
    async def update(
        cls, purchase_id: int, update_obj: PurchaseUpdateSchema
    ) -> PurchaseReadSchema:
        # update_data = update_obj.model_dump(
        #     exclude_unset=True,
        #     exclude_none=True,
        #     exclude={"products", "drinks"}
        # )
        # purchase = await PurchaseRepository().update(purchase_id, **update_data)
        # if not purchase:
        #     raise NotFoundError(f"Purchase with id {purchase_id}")
        # return PurchaseReadSchema.model_validate(purchase)
        dump = update_obj.model_dump(exclude_unset=True, exclude_none=True)

        products = dump.pop("products", None)   # list or None
        drinks = dump.pop("drinks", None)

        
        purchase = await PurchaseRepository().update(purchase_id, **dump)
        if not purchase:
            raise NotFoundError(f"Purchase with id {purchase_id}")

        
        if products is not None:
            await PurchaseRepository.replace_products(purchase_id, products)

        if drinks is not None:
            await PurchaseRepository.replace_drinks(purchase_id, drinks)
            
        purchase = await PurchaseRepository().get(purchase_id)
        return PurchaseReadSchema.model_validate(purchase)

