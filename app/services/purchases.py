from fastapi import HTTPException
from ..repositories.purchases import purchases_repository
from ..services.products import ProductService, ProductReadSchema
from ..schemas.purchases import PurchaseCreate, PurchaseRead


class PurchaseService:
    async def create_purchase(self, payload: PurchaseCreate):
        purchase = await purchases_repository.create_purchase(payload.model_dump())
        products = [ProductReadSchema.model_validate(p) for p in purchase.products]
        product_item_list = ProductService.normalize_items(payload.products, products)
        return PurchaseRead.model_validate({**purchase.__dict__, 'products': product_item_list})
    
    async def get_purchase_by_id(self, purchase_id: int) -> PurchaseRead:
        purchase = await purchases_repository.get_purchase_by_id(purchase_id)

        if purchase is None:
            raise HTTPException(status_code=404, detail="Purchase not found")
        return PurchaseRead.from_model(purchase)


purchases_service = PurchaseService()
