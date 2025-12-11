from __future__ import annotations
from typing import Annotated
from pydantic import AfterValidator, Field, computed_field, BeforeValidator, PlainSerializer

from app.models.drink import Drink
from app.models.product import Product
from app.models.purchase import Purchase
from app.schemas.drinks import DrinkItemCreateSchema, DrinkItemReadSchema, DrinkReadBaseSchema, DrinkReadSchema
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelReadSchema
from .products import ProductItemCreateSchema, ProductItemReadSchema, ProductReadBaseSchema
from .promo_code import PromoCodeRead
from .gift_cards import GiftCardRead
from ..enums import PurchasePaymentTypeEnum
from ..validators import length_validator, conditional_validator


class PurchaseDrinkRead(ModelReadSchema):
    drink: DrinkReadBaseSchema
    quantity: int


class PurchaseProductRead(ModelReadSchema):
    product: ProductReadBaseSchema
    quantity: int
    
class PurchaseDrinkItemCreateSchema(ModelCreateSchema):
    drink_id: int = Field()
    quantity: int = Field()


class PurchaseProductItemCreateSchema(ModelCreateSchema):
    product_id: int = Field()
    quantity: int = Field()

class PurchaseCreate(ModelCreateSchema):
    customer_id: int | None = Field(default=None)
    promo_code_id: int | None = Field(default=None)
    gift_card_id: int | None = Field(default=None)

    products: Annotated[
        list[PurchaseProductItemCreateSchema],
        BeforeValidator(lambda x: length_validator(x, min_len=1)),
        AfterValidator(
            lambda x: conditional_validator(
                x,
                cb=lambda x: not any(e.quantity == 0 for e in x),
                msg="Each item must have quantity of at least 1.",
            )
        ),
    ] = Field()

    drinks: Annotated[
        list[PurchaseDrinkItemCreateSchema],
        BeforeValidator(lambda x: length_validator(x, min_len=1)),
        AfterValidator(
            lambda x: conditional_validator(
                x,
                cb=lambda x: not any(e.quantity == 0 for e in x),
                msg="Each item must have quantity of at least 1.",
            )
        ),
    ] = Field()

    payment_method: PurchasePaymentTypeEnum = Field()



class PurchaseRead(ModelReadSchemaWithIDDates):
    customer_id: int | None = Field(default=None)
    promo_code: Annotated[PromoCodeRead | None, PlainSerializer(lambda x: x.id if x else x)] = Field(default=None, serialization_alias='promo_code_id')
    gift_card: Annotated[GiftCardRead | None, PlainSerializer(lambda x: x.id if x else x)] = Field(default=None, serialization_alias='gift_card_id')
    products: list[ProductItemReadSchema] = Field(default_factory=list)
    drinks: list[PurchaseDrinkRead] = Field(default_factory=list)
    payment_method: PurchasePaymentTypeEnum = Field()

    @computed_field(return_type=float)
    @property
    def purchase_total(self) -> float:
        _total = 0.0
        _total += sum((p.sale_price * p.quantity) for p in self.products)
        _total += sum((d.sale_price * d.quantity) for d in self.drinks)
        if promo_code := self.promo_code:
            if promo_code.type == "flat":
                _total -= promo_code.amount
            else:
                _total -= (_total * (promo_code.amount / 100))

            if _total <= 0:
                return 0.0

        if gift_card := self.gift_card:
            amount_used = min(_total, float(gift_card.remaining_balance))
            _total -= amount_used

        if _total < 0:
            _total = 0.0

        return round(_total, 2)