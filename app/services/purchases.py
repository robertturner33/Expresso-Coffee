from ..exceptions import NotFoundError
from ..repositories.purchases import purchases_repository
from ..services.products import ProductService, ProductReadSchema, ProductItemCreateSchema
from ..schemas.purchases import PurchaseCreate, PurchaseRead


class PurchaseService:
    async def create(self, payload: PurchaseCreate):
        purchase = await purchases_repository.create(payload.model_dump())
        products = [ProductReadSchema.model_validate(p) for p in purchase.products]
        product_item_list = ProductService.normalize_items(payload.products, products)
        return PurchaseRead.model_validate(
            {**purchase.__dict__, "products": product_item_list}
        )

    async def get_by_id(self, id: int) -> PurchaseRead:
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
        return PurchaseRead.model_validate({**purchase.__dict__, "products": product_item_list})


purchases_service = PurchaseService()
