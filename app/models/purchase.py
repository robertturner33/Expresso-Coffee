from __future__ import annotations
from sqlalchemy import ForeignKey, Integer, String, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel
from typing import TYPE_CHECKING
from .purchase_product import PurchaseProduct 
from ..enums import PurchasePaymentTypeEnum

if TYPE_CHECKING:
    from .customer import Customer
    from .promo_code import PromoCode
    from .gift_card import GiftCard
    from .product import Product

class Purchase(BaseORMModel):
    __tablename__ = "purchases"

    customer_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("customers.id"), nullable=True)
    promo_code_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("promo_codes.id"), nullable=True)
    gift_card_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("giftcards.id"), nullable=True)
    payment_method: Mapped[PurchasePaymentTypeEnum] = mapped_column(String(30), nullable=False)
    
    promo_code: Mapped["PromoCode | None"] = relationship(foreign_keys=[promo_code_id], lazy="immediate" )
    customer: Mapped["Customer | None"] = relationship(foreign_keys=[customer_id], lazy="immediate")
    gift_card: Mapped["GiftCard | None"] = relationship(foreign_keys=[gift_card_id], lazy="immediate")
    product_list: Mapped[list["PurchaseProduct"]] = relationship(
        "PurchaseProduct",
        cascade="all, delete-orphan",
        lazy="immediate"
        )
    products: Mapped[list["Product"]] = relationship(secondary="purchase_products", lazy="immediate")
    __table_args__ = (
        CheckConstraint(
            payment_method.in_([e.value for e in PurchasePaymentTypeEnum]),
            name="check_product_type_valid",
        ),
    )


__all__ = ["Purchase"]
