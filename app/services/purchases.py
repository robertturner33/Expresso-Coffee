from ..exceptions import NotFoundError
from ..repositories.purchases import purchases_repository
from ..services.products import ProductService, ProductReadSchema, ProductItemCreateSchema
from ..schemas.purchases import PurchaseCreate, PurchaseReadSchema, PurchaseGetParamsSchema


class PurchaseService:
    async def create(self, payload: PurchaseCreate):
        purchase = await purchases_repository.create(payload.model_dump())
        products = [ProductReadSchema.model_validate(p) for p in purchase.products]
        product_item_list = ProductService.normalize_items(payload.products, products)
        return PurchaseReadSchema.model_validate(
            {**purchase.__dict__, "products": product_item_list}
        )

 

    async def get_by_id(self, id: int) -> PurchaseReadSchema:
        purchase = await purchases_repository.get(id)
        if purchase is None:
            raise NotFoundError(f"Purchase with id '{id}'")
        products = [ProductReadSchema.model_validate(p) for p in purchase.products]
        product_list = [
            ProductItemCreateSchema.model_validate(
                {
                    "product_id": link.product_id,
                    "quantity": link.quantity,
                }
            )
            for link in purchase.product_list
        ]
        product_item_list = ProductService.normalize_items(product_list, products)
        return PurchaseReadSchema.model_validate({**purchase.__dict__, "products": product_item_list})

    async def bulk_get(self, params: PurchaseGetParamsSchema | None) -> list[PurchaseReadSchema]:
        """
        Retrieve all purchases, optionally filtered by filters.
        Args:
            gift_card_code (str | None): If provided, filters purchases associated with the given gift card code.
        Returns:
            Sequence[PurchaseReadSchema]: A list of Purchase instances matching the criteria.
        """
        _params = params.model_dump(exclude_unset=True, exclude_none=True) if params else {}
        purchases = await purchases_repository.bulk_get(**_params)
        purchase_read_list = []
        for purchase in purchases:
            products = [ProductReadSchema.model_validate(p) for p in purchase.products]
            product_list = [
                ProductItemCreateSchema.model_validate(
                    {
                        "product_id": link.product_id,
                        "quantity": link.quantity,
                    }
                )
                for link in purchase.product_list
            ]
            product_item_list = ProductService.normalize_items(product_list, products)
            purchase_read_list.append(
                PurchaseReadSchema.model_validate({**purchase.__dict__, "products": product_item_list})
            )
        return purchase_read_list
    
purchases_service = PurchaseService()
