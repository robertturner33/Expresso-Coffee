from __future__ import annotations
from typing import Annotated
from pydantic import AfterValidator, Field, computed_field, BeforeValidator, PlainSerializer

from app.models.product import Product
from app.models.purchase import Purchase
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelReadSchema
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

    @classmethod
    def from_model(cls, purchase: Purchase) -> "PurchaseRead":
        products_data: list[PurchaseProductRead] = []
        products_by_id = {p.id: p for p in purchase.products}

        for link in purchase.product_list:
            product = products_by_id.get(link.product_id)
            if product is None:
                continue

            products_data.append(
                PurchaseProductRead(
                    product=ProductReadBaseSchema(
                        id=product.id,
                        name=product.name,
                        purchasing_cost=product.purchasing_cost,
                        markup_percentage=product.markup_percentage,
                    ),
                    quantity=int(link.quantity),
                )
            )

        data = {
            "id": purchase.id,
            "customer_id": purchase.customer_id,
            "promo_code": purchase.promo_code,
            "gift_card": purchase.gift_card,
            "created_at": purchase.created_at,
            "updated_at": purchase.updated_at,
            "products": products_data,
            "payment_method": purchase.payment_method,
        }
        return cls.model_validate(data)