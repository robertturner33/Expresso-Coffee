from __future__ import annotations
from typing import Annotated
from pydantic import Field, computed_field, BeforeValidator, PlainSerializer
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelReadSchema
from .products import ProductItemCreateSchema, ProductItemReadSchema, ProductReadBaseSchema
from .promo_code import PromoCodeRead
from .gift_cards import GiftCardRead
from ..enums import PurchasePaymentTypeEnum


class PurchaseProductRead(ModelReadSchema):
    product: ProductReadBaseSchema
    quantity: int
    
    
class PurchaseCreate(ModelCreateSchema):
    customer_id: int | None = Field(default=None)
    promo_code_id: int | None = Field(default=None)
    gift_card_id: int | None = Field(default=None)
    product_list: list[ProductItemCreateSchema] = Field(default_factory=list)
    payment_method: PurchasePaymentTypeEnum = Field()


class PurchaseRead(ModelReadSchemaWithIDDates):
    customer_id: int | None = Field(default=None)
    promo_code: Annotated[PromoCodeRead | None, PlainSerializer(lambda x: x.id if x else x)] = Field(default=None, serialization_alias='promo_code_id')
    gift_card: Annotated[GiftCardRead | None, PlainSerializer(lambda x: x.id if x else x)] = Field(default=None, serialization_alias='gift_card_id')
    products: list[ProductItemReadSchema] = Field(default_factory=list)
    payment_method: PurchasePaymentTypeEnum = Field()

    @computed_field(return_type=float)
    @property
    def purchase_total(self) -> float:
        _total = sum([(p.sale_price * p.quantity) for p in self.products])
        if promo_code := self.promo_code:
            if promo_code.type == "flat":
                _total = _total - promo_code.amount
            else:
                _total = _total - (_total * (promo_code.amount / 100))
            if _total <= 0:
                return 0

        if gift_card := self.gift_card:
            _total = _total - float(gift_card.remaining_balance)

        return round(_total, 2)
