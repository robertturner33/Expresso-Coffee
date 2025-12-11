from __future__ import annotations
from sqlalchemy import ForeignKey, Integer, String, CheckConstraint, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship


from .base import BaseORMModel, SecondaryORMTable
from typing import TYPE_CHECKING
from ..enums import PurchasePaymentTypeEnum

if TYPE_CHECKING:
    from .customer import Customer
    from .promo_code import PromoCode
    from .gift_card import GiftCard
    from .product import Product
    from .drink import Drink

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
    drink_list: Mapped[list["PurchaseDrink"]] = relationship(
    "PurchaseDrink",
    back_populates="purchase",
    cascade="all, delete-orphan",
    lazy="immediate",
)
    products: Mapped[list["Product"]] = relationship(secondary="purchase_products", lazy="immediate", viewonly=True)
    drinks: Mapped[list["Drink"]] = relationship(secondary="purchase_drinks", lazy="immediate", viewonly=True)

    __table_args__ = (
        CheckConstraint(
            payment_method.in_([e.value for e in PurchasePaymentTypeEnum]),
            name="check_product_type_valid",
        ),
    )

class PurchaseProduct(SecondaryORMTable):
    __tablename__ = "purchase_products"

    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)

class PurchaseDrink(BaseORMModel):
    __tablename__ = "purchase_drinks"

    purchase_id: Mapped[int] = mapped_column(
        ForeignKey("purchases.id"), nullable=False
    )
    drink_id: Mapped[int] = mapped_column(
        ForeignKey("drinks.id"), nullable=False
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    purchase: Mapped["Purchase"] = relationship(
        "Purchase", back_populates="drink_list"
    )
    drink: Mapped["Drink"] = relationship("Drink")



__all__ = ["Purchase", "PurchaseProduct", "PurchaseDrink"]
