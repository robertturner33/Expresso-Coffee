from __future__ import annotations
from sqlalchemy import (
    ForeignKey,
    ForeignKeyConstraint,
    Integer,
    String,
    CheckConstraint,
    Float,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.associationproxy import association_proxy, AssociationProxy

from .base import BaseORMModel, SecondaryORMTable
from typing import TYPE_CHECKING
from ..enums import PurchasePaymentTypeEnum

if TYPE_CHECKING:
    from .customer import Customer
    from .promo_code import PromoCode
    from .gift_card import GiftCard
    from .product import Product
    from .drink import Drink


class PurchaseProduct(SecondaryORMTable):
    __tablename__ = "purchase_products"
    id: Mapped[int] = mapped_column(
        ForeignKey("products.id"), nullable=False, primary_key=True
    )
    purchase_id: Mapped[int] = mapped_column(
        ForeignKey("purchases.id"), nullable=False, primary_key=True
    )
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)
    product: Mapped["Product"] = relationship("Product", foreign_keys=[id], lazy="joined", uselist=False)
    __table_args__ = (
        ForeignKeyConstraint(
            ['id'], ["products.id"], name="fk_purchase_product_product_id"
        ),
        ForeignKeyConstraint(
            ['purchase_id'], ["purchases.id"], name="fk_purchase_product_purchase_id"
        ),
        UniqueConstraint("id", "purchase_id", name="uq_purchase_product_product_purchase"),
    )


class PurchaseDrink(SecondaryORMTable):
    __tablename__ = "purchase_drinks"
    id: Mapped[int] = mapped_column(
        ForeignKey("drinks.id"), nullable=False, primary_key=True
    )
    purchase_id: Mapped[int] = mapped_column(
        ForeignKey("purchases.id"), nullable=False, primary_key=True
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    drink: Mapped["Drink"] = relationship("Drink", foreign_keys=[id], lazy="joined", uselist=False)
    __table_args__ = (
        ForeignKeyConstraint(['id'], ["drinks.id"], name="fk_purchase_drink_drink_id"),
        ForeignKeyConstraint(
            ['purchase_id'], ["purchases.id"], name="fk_purchase_drink_purchase_id"
        ),
        UniqueConstraint("id", "purchase_id", name="uq_purchase_drink_drink_purchase"),
    )


class Purchase(BaseORMModel):
    __tablename__ = "purchases"

    customer_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("customers.id"), nullable=True
    )
    promo_code_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("promo_codes.id"), nullable=True
    )
    gift_card_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("giftcards.id"), nullable=True
    )
    payment_method: Mapped[PurchasePaymentTypeEnum] = mapped_column(
        String(30), nullable=False
    )

    promo_code: Mapped["PromoCode | None"] = relationship(
        foreign_keys=[promo_code_id], lazy="immediate"
    )
    customer: Mapped["Customer | None"] = relationship(
        foreign_keys=[customer_id], lazy="immediate"
    )
    gift_card: Mapped["GiftCard | None"] = relationship(
        foreign_keys=[gift_card_id], lazy="immediate"
    )

    product_list: Mapped[list["PurchaseProduct"]] = relationship(
        "PurchaseProduct",
        cascade="all, delete-orphan",
        lazy="immediate",
        uselist=True,
        primaryjoin="Purchase.id==PurchaseProduct.purchase_id",
        foreign_keys=[PurchaseProduct.purchase_id],
    )
    drink_list: Mapped[list["PurchaseDrink"]] = relationship(
        "PurchaseDrink",
        cascade="all, delete-orphan",
        lazy="immediate",
        uselist=True,
        primaryjoin="Purchase.id==PurchaseDrink.purchase_id",
        foreign_keys=[PurchaseDrink.purchase_id],
    )
    products: AssociationProxy[list["Product"]] = association_proxy(
        "product_list", "product"
    )
    drinks: AssociationProxy[list["Drink"]] = association_proxy("drink_list", "drink")

    __table_args__ = (
        CheckConstraint(
            payment_method.in_([e.value for e in PurchasePaymentTypeEnum]),
            name="check_product_type_valid",
        ),
    )


__all__ = ["Purchase", "PurchaseProduct", "PurchaseDrink"]
