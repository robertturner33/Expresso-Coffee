from __future__ import annotations
from sqlalchemy import ForeignKey, ForeignKeyConstraint, Integer, String, CheckConstraint, Float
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
        lazy="immediate",
        viewonly=True,
        )
    drink_list: Mapped[list["PurchaseDrink"]] = relationship(
        "PurchaseDrink",
        cascade="all, delete-orphan",
        lazy="immediate",
        viewonly=True,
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
    id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False, primary_key=True)
    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), nullable=False, primary_key=True)
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)

    __table_args__ = (
        ForeignKeyConstraint(
            [id],['purchases.id'],
            name='fk_purchase_product_product_id'
        ),
        ForeignKeyConstraint(
            [purchase_id], ['purchases.id'],
            name='fk_purchase_product_purchase_id'
        ),

    )

class PurchaseDrink(SecondaryORMTable):
    __tablename__ = "purchase_drinks"
    id: Mapped[int] = mapped_column(ForeignKey("drinks.id"), nullable=False, primary_key=True)
    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), nullable=False, primary_key=True)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    __table_args__ = (
        ForeignKeyConstraint(
            [id],['drinks.id'],
            name='fk_purchase_drink_drink_id'
        ),
        ForeignKeyConstraint(
            [purchase_id], ['purchases.id'],
            name='fk_purchase_drink_purchase_id'
        ),
    )
__all__ = ["Purchase", "PurchaseProduct", "PurchaseDrink"]
