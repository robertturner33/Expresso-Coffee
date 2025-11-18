from typing import Any
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict, computed_field, field_validator
from app.models import gift_card
from validators import normalize_payment_method, validate_payment_method, validate_products_not_empty
from sqlalchemy import Table


class ProductQty(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)
    sale_price: float = Field(ge=0)

class PurchaseCreate(BaseModel):
    customer_id: int | None = None
    promo_code_id: int | None = None
    gift_card_id: int | None = None
    purchase_total: float = Field(ge=0)
    products: list[ProductQty] = Field(min_length=1)
    payment_method: str = Field(min_length=1, max_length=30)

    @field_validator("payment_method")
    @classmethod
    def valid_payment_method(cls, v: str) -> str:
        allowed = {"cash", "credit", "gift card", "debit"}
        if v.lower() not in allowed:
            raise ValueError(f"payment_method must be one of {sorted(allowed)}")
        return v.lower()


class PurchaseOut(BaseModel):
    id: int
    customer_id: int
    promo_code_id: int | None
    purchase_date: datetime | None = None
    products: list[ProductQty] | list[Any]
    payment_method: str

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def purchase_total(self) -> float:
        price = sum(item.sale_price * item.quantity for item in self.products)
        return round(price, 2)