from ..repositories.purchases import purchases_repository
from ..services.products import ProductService, ProductReadSchema
from ..schemas.purchases import PurchaseCreate, PurchaseRead

class PurchaseService:
    async def create_purchase(self, payload: PurchaseCreate):
        purchase = await purchases_repository.create_purchase(payload.model_dump())
        products = [ProductReadSchema.model_validate(p) for p in purchase.products]
        product_item_list = ProductService.normalize_items(payload.product_list, products)
        return PurchaseRead.model_validate({**purchase.__dict__, 'products': product_item_list})

purchases_service = PurchaseService()
