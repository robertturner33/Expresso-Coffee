from __future__ import annotations 
from pydantic import BaseModel
from sqlalchemy import ForeignKey, Integer, Float, String, DateTime, JSON, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from .customer import Customer
    from .promo_code import PromoCode
    from .product import Product
    from .gift_card import GiftCard



class Purchase(BaseModel):
    __tablename__ = "purchases"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    customer_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("customer.id"), nullable=False)
    promo_code_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("promo_code.id"), nullable=True)
    gift_card_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("gift_cards.id"), nullable=True)
    created_date: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    purchase_total: Mapped[float] = mapped_column(Float, nullable=False)
    products: Mapped[list] = mapped_column(JSON, nullable=False)
    payment_method: Mapped[str] = mapped_column(String(30), nullable=False)
    
    

    customers: Mapped["Customer"] = relationship("Customer", secondary="purchase_customers", lazy="immediate")
    promo_codes: Mapped["PromoCode"] = relationship("PromoCode", secondary="purchase_promo_codes", lazy="immediate")
    product_list: Mapped[list["Product"]] = relationship("Product", secondary="purchase_products", lazy="immediate")
    gift_cards: Mapped["GiftCard"] = relationship("GiftCard", secondary="purchase_gift_cards", lazy="immediate")

__all__ = ['Purchase']
