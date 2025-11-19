from __future__ import annotations
from datetime import datetime
from typing import Annotated, Any, List
from pydantic import BaseModel, Field, ConfigDict
from pydantic.functional_validators import BeforeValidator, AfterValidator
from ..validators import (normalize_payment_method,validate_payment_method,validate_products_not_empty)
from ..models.base import BaseORMModel


class ProductQty(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


PaymentMethodType = Annotated[str,BeforeValidator(normalize_payment_method),AfterValidator(validate_payment_method)]
ProductsType = Annotated[List[ProductQty], AfterValidator(validate_products_not_empty)]


class PurchaseCreate(BaseORMModel):
    customer_id: Annotated[int | None, Field(gt=0)] = None
    promo_code_id: Annotated[int | None, Field(gt=0)] = None
    gift_card_id: Annotated[int | None, Field(gt=0)] = None
    products: ProductsType
    payment_method: PaymentMethodType

    model_config = ConfigDict(extra="forbid")


class PurchaseOut(BaseORMModel):
    customer_id: int | None
    promo_code_id: int | None
    gift_card_id: int | None
    products: list[ProductQty] | list[Any]
    payment_method: str

    model_config = ConfigDict(from_attributes=True,populate_by_name=True)

    @property
    @computed_field
    def purchase_total(self) -> float:
        price = sum(item.sale_price * item.quantity for item in self.products)
        return round(price, 2)