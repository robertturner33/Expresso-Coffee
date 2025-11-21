from __future__ import annotations
from datetime import datetime
from typing import Annotated, Any
from click import INT
from pydantic import Field, computed_field
from pydantic.functional_validators import BeforeValidator, AfterValidator
from ..validators import (
    normalize_payment_method,
)
from .base import ModelCreateSchema, ModelReadSchemaWithIDDates, ModelReadSchema
from .products import ProductReadSchema
from .promo_code import PromoCodeRead
from .gift_cards import Gift_Card_Read



class PurchaseProductCreate(ModelCreateSchema):
    product_id: int = Field()
    quantity: int  = Field()

class PurchaseProductRead(ModelReadSchema):
    product: ProductReadSchema
    quantity: int = Field(gt=0)

    @computed_field(return_type=float)
    @property

    def price(self) -> float:
        return self.product.sale_price * self.quantity
    

    @property
    def name(self):
        return self.product.name
    
    @property
    def id(self) -> int:
        return self.product.id
    
    def model_dump(self):
        model_dict =  super().model_dump()
        return {
            "id": model_dict['product']['id'],
            "quantity": model_dict['quantity'],
            "name": model_dict['product']['name'],
            "sale_price": model_dict["total_price"]
        }

class PurchaseCreate(ModelCreateSchema):
    customer_id: int | None =  Field(default=None)
    promo_code_id: int | None =  Field(default=None)
    gift_card_id: int | None =  Field(default=None)
    product_list: list[PurchaseProductCreate] = Field(default_factory=list)
    payment_method: Annotated[str, BeforeValidator(normalize_payment_method)]

class PurchaseRead(ModelReadSchemaWithIDDates):
    customer_id: int | None = Field(default=None)
    promo_code: PromoCodeRead  | None = Field(default=None)
    gift_card: Gift_Card_Read | None = Field(default=None)
    products: list[PurchaseProductRead]  = Field(default_factory=list)
    payment_method: str = Field()

    @computed_field(return_type=float)
    @property

    def purchase_total(self) -> float:
        _total = sum([p.price for p in self.products])
        if promo_code := self.promo_code:
            if promo_code.type == 'flat':
                _total = _total - promo_code.amount
            else:
                _total =  _total- (_total * (promo_code.amount / 100))
            if _total <= 0:
                return 0
            
        if gift_card := self.gift_card:
            _total =  _total - float(gift_card.remaining_balance)
        
        return round(_total, 2)
    
    def model_dump(self):
        model_dict = super().model_dump()
        products = [
            {
                'id': p.id,
                'name': p.name,
                'quantity': p.quantity,
                'price': p.price
            } 
            for p in self.products
        ]
        model_dict['products'] = products
        return model_dict