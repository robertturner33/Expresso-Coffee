from __future__ import annotations
from sqlalchemy import ForeignKeyConstraint, Integer, String, Boolean, ForeignKey, Float, UniqueConstraint
from .base import BaseORMModel, SecondaryORMTable
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.associationproxy import association_proxy, AssociationProxy
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from .product import Product


class Customer(BaseORMModel):
    __tablename__ = "customers"

    active: Mapped[bool] = mapped_column(Boolean(), nullable=False, default=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(), nullable=False, unique=True)
    phone_number: Mapped[str] = mapped_column(String(10), nullable=False)
    lifetime_spent: Mapped[float] = mapped_column(Float(), nullable=False, default=0.00)
    cart: Mapped["Cart"] = relationship(
        "Cart",
        uselist=False,
        cascade="all, delete-orphan",
        lazy="immediate",
    )


class CartProduct(SecondaryORMTable):
    __tablename__ = "cart_products"
    id: Mapped[int] = mapped_column(
        ForeignKey("products.id"), nullable=False, primary_key=True
    )
    cart_id: Mapped[int] = mapped_column(
        ForeignKey("carts.id"), nullable=False, primary_key=True
    )
    quantity: Mapped[int] = mapped_column(Integer(), nullable=False)
    product: Mapped["Product"] = relationship(foreign_keys=[id], lazy="joined", uselist=False)
    __table_args__ = (
        ForeignKeyConstraint(
            name="fk_cart_product_product_id",
            columns=["id"],
            refcolumns=["products.id"],
        ),
        ForeignKeyConstraint(
            name="fk_cart_product_cart_id",
            columns=["cart_id"],
            refcolumns=["carts.id"],
        ),
        UniqueConstraint("id", "cart_id", name="uq_cart_product_product_cart"),
    )


class Cart(SecondaryORMTable):
    __tablename__ = "carts"
    id: Mapped[int] = mapped_column(
        Integer(),
        ForeignKey("customers.id", ondelete="CASCADE"),
        nullable=False,
        primary_key=True,
    )

    product_list: Mapped[list["CartProduct"]] = relationship(
        "CartProduct",
        cascade="all, delete-orphan",
        lazy="immediate",
        primaryjoin="Cart.id==CartProduct.cart_id",
        foreign_keys=[CartProduct.cart_id],
    )
    products: AssociationProxy[list["Product"]] = association_proxy(
        "product_list", "product"
    )


__all__ = ["Customer", "Cart", "CartProduct"]
