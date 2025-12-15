from __future__ import annotations
from typing import Annotated
from pydantic import AfterValidator, Field, computed_field, BeforeValidator, PlainSerializer
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelReadSchema, ModelUpdateSchema
from .products import ProductItemCreateSchema, ProductItemReadSchema, ProductReadBaseSchema
from .promo_code import PromoCodeRead
from .gift_cards import GiftCardRead
from ..enums import PurchasePaymentTypeEnum
from ..validators import length_validator, conditional_validator


class PurchaseProductRead(ModelReadSchema):
    product: ProductReadBaseSchema
    quantity: int
    
    
class PurchaseCreate(ModelCreateSchema):
    customer_id: int | None = Field(default=None)
    promo_code_id: int | None = Field(default=None)
    gift_card_id: int | None = Field(default=None)
    products: Annotated[
        list[ProductItemCreateSchema], 
        BeforeValidator(lambda x: length_validator(x, min_len=1)),
        AfterValidator(
            lambda x: conditional_validator(
                x, 
                cb = lambda x: not any([e for e in x if e.quantity == 0]),
                msg = "Each item must have quantity of at least 1."
            )
        )
    ] = Field()
    payment_method: PurchasePaymentTypeEnum = Field()


class PurchaseReadSchema(ModelReadSchemaWithIDDates):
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
            amount_used = min(_total, float(gift_card.remaining_balance))
    
            _total -= amount_used
        if _total < 0:
            _total = 0.0

        return round(_total, 2)
    
class PurchaseUpdateSchema(ModelUpdateSchema):
    products: Annotated[
        list[ItemQuantitySchema],
        BeforeValidator(lambda x: length_validator(x, min_len=1)),
        AfterValidator(
            lambda x: conditional_validator(
                x,
                cb=lambda x: not any(e.quantity <= 0 for e in x),
                msg="Each item must have quantity of at least 1.",
            )
        ),
    ] = Field(default_factory=list)

    drinks: Annotated[
        list[ItemQuantitySchema],
        BeforeValidator(lambda x: length_validator(x, min_len=1)),
        AfterValidator(
            lambda x: conditional_validator(
                x,
                cb=lambda x: not any(e.quantity <= 0 for e in x),
                msg="Each item must have quantity of at least 1.",
            )
        ),
    ] = Field(default_factory=list)
    

class PurchaseGetParamsSchema(ModelReadSchema):
    gift_card_code: str | None = Field(default=None)