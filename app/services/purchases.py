import pprint
from ..repositories.purchases import purchases_repository
from ..schemas.purchases import PurchaseCreate, PurchaseRead,  PurchaseProductRead
from ..schemas.products import ProductReadSchema

class PurchaseService:
    async def create_purchase(self, payload: PurchaseCreate):

        purchase = await purchases_repository.create_purchase(payload.model_dump())
        purchased_products = []
        for product in payload.product_list:
            _product  = next(p for p in purchase.products if p.id == product.product_id)
            purchased_products.append(
                PurchaseProductRead(product=ProductReadSchema.model_validate(_product),quantity= product.quantity)
            )
        pprint.pprint(purchased_products)
        
        setattr(purchase, 'products', purchased_products)
        return PurchaseRead.model_validate(purchase)


purchases_service = PurchaseService()
