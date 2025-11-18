from sqlalchemy import ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .purchase import Purchase
    from .product import Product

class PurchaseProductAssociation(BaseORMModel):
    __tablename__ = "purchase_products"

    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)

    purchase: Mapped["Purchase"] = relationship(back_populates="product_associations")
    product: Mapped["Product"] = relationship(lazy="selectin")

__all__ = ["PurchaseProductAssociation"]
