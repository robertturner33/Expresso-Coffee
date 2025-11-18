from sqlalchemy import ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column
from .base import BaseORMModel

class PurchaseProductAssociation(BaseORMModel):
    __tablename__ = "purchase_products"

    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)

class PurchaseGiftCardAssociation(BaseORMModel):
    __tablename__ = "purchase_gift_cards"

    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), primary_key=True)
    gift_card_id: Mapped[int] = mapped_column(ForeignKey("gift_cards.id"), primary_key=True)

class PurchasePromoCodeAssociation(BaseORMModel):
    __tablename__ = "purchase_promo_codes"

    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), primary_key=True)
    promo_code_id: Mapped[int] = mapped_column(ForeignKey("promo_codes.id"), primary_key=True)

class PurchaseCustomerAssociation(BaseORMModel):
    __tablename__ = "purchase_customers"

    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), primary_key=True)

__all__ = [
    "PurchaseProductAssociation",
    "PurchaseGiftCardAssociation",
    "PurchasePromoCodeAssociation",
    "PurchaseCustomerAssociation",
]