from sqlalchemy import ForeignKeyConstraint, Integer, String, Boolean, ForeignKey, Float
from .base import BaseORMModel, SecondaryORMTable
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from .product import Product

class Customer(BaseORMModel):
    __tablename__ = "customers"

    active: Mapped[bool] = mapped_column(Boolean(), nullable=False, default=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(), nullable=False, unique=True )
    phone_number: Mapped[str] = mapped_column(String(10), nullable=False)
    lifetime_spent: Mapped[float] = mapped_column(Float(), nullable=False, default=0.00)
    cart: Mapped["Cart"] = relationship(
        "Cart", 
        back_populates="customer", 
        uselist=False, 
        cascade="all, delete-orphan",
        lazy="immediate"
    )


class Cart(SecondaryORMTable):
    __tablename__ = 'carts'
    id: Mapped[int] = mapped_column(
        Integer(),
        ForeignKey("customers.id", ondelete="CASCADE"),
        nullable=False,
        primary_key=True,
        autoincrement=False,
    )
    customer: Mapped["Customer"] = relationship(
        "Customer", back_populates="cart", uselist=False
    )
    product_list: Mapped[list["CartProduct"]] = relationship(
        "CartProduct",
        cascade="all, delete-orphan",
        lazy="immediate",
    )
    products: Mapped[list["Product"]] = relationship(secondary="cart_products", lazy="immediate", viewonly=True)

class CartProduct(SecondaryORMTable):
    __tablename__ = "cart_products"
    id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False, primary_key=True)
    cart_id: Mapped[int] = mapped_column(ForeignKey("carts.id"), nullable=False, primary_key=True)
    quantity: Mapped[int] = mapped_column(Integer(), nullable=False)

    __table_args__ = (
        ForeignKeyConstraint(
            ['id'], ['products.id'], name='fk_cart_product_product_id'
        ),
         ForeignKeyConstraint(
            ['cart_id'], ['carts.id'], name='fk_cart_product_cart_id'
        ),
    )

__all__ = ['Customer', 'Cart', "CartProduct"]
