from __future__ import annotations 
from sqlalchemy import ForeignKey, Integer, Float, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel
from purchase_products_association import PurchaseProductAssociation
from typing import TYPE_CHECKING, List


if TYPE_CHECKING:
    from .customer import Customer
    from .promo_code import PromoCode
    from .gift_card import GiftCard



class Purchase(BaseORMModel):
    __tablename__ = "purchases"

    customer_id: Mapped[int | None] = mapped_column(Integer,ForeignKey("customer.id"), nullable=False)
    promo_code_id: Mapped[int | None] = mapped_column(Integer,ForeignKey("promo_code.id"), nullable=True)
    gift_card_id: Mapped[int | None] = mapped_column(Integer,ForeignKey("gift_cards.id"), nullable=True)
    purchase_total: Mapped[float] = mapped_column(Float, nullable=False)
    payment_method: Mapped[str] = mapped_column(String(30), nullable=False)
    

    promo_code: Mapped["PromoCode"] = relationship(back_populates="purchases", foreign_keys=[promo_code_id],lazy="selectin")
    customer: Mapped["Customer"] = relationship(back_populates="purchases",foreign_keys=[customer_id],lazy="selectin")
    gift_card: Mapped["GiftCard"] = relationship(back_populates="purchases",foreign_keys=[gift_card_id],lazy="selectin")
    product_associations: Mapped[List[PurchaseProductAssociation]] = relationship(back_populates="purchase",cascade="all, delete-orphan",lazy="selectin")

__all__ = ['Purchase']

