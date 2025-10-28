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
        total = data.purchase_total
        if total is None:
            if all(getattr(item, "unit_price", None) is not None for item in data.products):
                total = round(sum(item.unit_price * item.quantity for item in data.products), 2)
            else:
                total = 0.0

        products_payload: List[Dict[str, Any]] = []
        for item in data.products:
            row = {"product_id": item.product_id, "quantity": item.quantity}
            if item.unit_price is not None:
                row["unit_price"] = float(item.unit_price)
            products_payload.append(row)

        model = Purchase(
            customer_id=data.customer_id,
            promo_code_id=data.promo_code_id,
            purchase_date=data.purchase_date or datetime.utcnow(),
            purchase_total=float(total),
            products=products_payload,
            payment_method=data.payment_method,
        )

        created = self.repo.create_purchase(model)
        return PurchaseView.model_validate(created,update={"products": [{"product_id": r["product_id"], "quantity": r["quantity"]} for r in products_payload]},)
