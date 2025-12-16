from __future__ import annotations
from typing import Annotated
from pydantic import (
    AfterValidator,
    Field,
    computed_field,
    BeforeValidator,
    PlainSerializer,
    model_serializer
)

from .base import (
    ModelCreateSchema,
    ModelReadSchemaWithIDDates,
    ModelReadSchema,
    ItemQuantitySchema,
    ModelUpdateSchema,
)
from .drinks import DrinkReadSchema
from .products import ProductReadSchema
from .promo_code import PromoCodeRead
from .gift_cards import GiftCardRead
from ..enums import PurchasePaymentTypeEnum
from ..validators import length_validator, conditional_validator


class PurchaseCreateSchema(ModelCreateSchema):
    customer_id: int | None = Field(default=None)
    promo_code_id: int | None = Field(default=None)
    gift_card_id: int | None = Field(default=None)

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

    payment_method: PurchasePaymentTypeEnum = Field()

class PurchaseUpdateSchema(ModelUpdateSchema):
    customer_id: int | None = Field(default=None)
    promo_code_id: int | None = Field(default=None)
    gift_card_id: int | None = Field(default=None)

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

    payment_method: PurchasePaymentTypeEnum | None = Field(default=None)
    

class PurchaseReadSchema(ModelReadSchemaWithIDDates):
    customer_id: int | None = Field(default=None)
    promo_code: Annotated[
        PromoCodeRead | None, PlainSerializer(lambda x: x.id if x else x)
    ] = Field(default=None, serialization_alias="promo_code_id")
    gift_card: Annotated[
        GiftCardRead | None, PlainSerializer(lambda x: x.id if x else x)
    ] = Field(default=None, serialization_alias="gift_card_id")
    products: list[ProductReadSchema] = Field(exclude=True)
    product_list: list[ItemQuantitySchema] = Field()
    drinks: list[DrinkReadSchema] = Field(exclude=True)
    drink_list: list[ItemQuantitySchema] = Field()
    payment_method: PurchasePaymentTypeEnum = Field()

    @computed_field(return_type=float)
    @property
    def purchase_total(self) -> float:
        _total = 0.0
        if len(self.products):
            for idx, product in enumerate(self.products):
                _total += product.sale_price * self.product_list[idx].quantity

        if len(self.drinks):
            for idx, drink in enumerate(self.drinks):
                _total += drink.sale_price * self.drink_list[idx].quantity

        if promo_code := self.promo_code:
            if promo_code.type == "flat":
                _total -= promo_code.amount
            else:
                _total -= _total * (promo_code.amount / 100)

            if _total <= 0:
                return 0.0

        if gift_card := self.gift_card:
            amount_used = min(_total, float(gift_card.remaining_balance))
            _total -= amount_used

        if _total < 0:
            _total = 0.0

        return round(_total, 2)

    def model_dump(self, *args, **kwargs) -> dict:
        return self.serialize_purchase(super().model_dump(*args, **kwargs))
    
    @model_serializer(mode="wrap")
    def serialize_purchase(self, handler) -> dict:
        return self.serialize_data(handler(self))
    
    def serialize_data(self, data: dict) -> dict:
        product_list = data.pop("product_list", [])
        drink_list = data.pop("drink_list", [])
        for idx, product_item in enumerate(product_list):
            product_item['name'] = self.products[idx].name
            product_item['sale_price'] = self.products[idx].sale_price
        for idx, drink in enumerate(drink_list):
            drink['name'] = self.drinks[idx].name
            drink['sale_price'] = self.drinks[idx].sale_price
        data['products'] = product_list
        data['drinks'] = drink_list
        return data
class PurchaseGetParamsSchema(ModelReadSchema):
    gift_card_code: str | None = Field(default=None)


