from ..repositories.purchases import purchases_repository
from ..schemas.purchases import PurchaseCreate, PurchaseOut



class PurchaseService:

    async def create_purchase(self, payload: PurchaseCreate):
        purchase = await purchases_repository.create_purchase(payload.model_dump())
        return PurchaseOut.model_validate(purchase)
    
purchases_service = PurchaseService()