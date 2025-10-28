from typing import Any, Dict, List
from datetime import datetime
from sqlalchemy.orm import Session
from app.purchase.schema import PurchaseCreate, PurchaseView
from app.purchase.model import Purchase
from app.purchase.repository import PurchaseRepository

class PurchaseService:
    def __init__(self, session: Session) -> None:
        self.repo = PurchaseRepository(session)

    def create_purchase(self, payload: Dict[str, Any]) -> PurchaseView:
        data = PurchaseCreate.model_validate(payload)
        data_dict = data.model_dump()

        total = data_dict.get("purchase_total")
        products = data_dict["products"]
        payment_method = data_dict["payment_method"]
        customer_id = data_dict.get("customer_id")
        promo_code_id = data_dict.get("promo_code_id")
        purchase_date = data_dict.get("purchase_date") or datetime.utcnow()
        if total is None:
            if all(getattr(item, "unit_price", None) is not None for item in data.products):
                total = round(sum(item.unit_price * item.quantity for item in data.products), 2)
            else:
                total = 0.0
        model = Purchase(
            customer_id=customer_id,
            promo_code_id=promo_code_id,
            purchase_date=purchase_date,
            purchase_total=float(total),
            products=products,
            payment_method=payment_method,
        )
        created = self.repo.create_purchase(model)
        response_products = [{"product_id": p["product_id"], "quantity": p["quantity"]} for p in products]
        return PurchaseView.model_validate(created, update={"products": response_products})
