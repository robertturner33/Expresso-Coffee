from sqlalchemy import ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column
from .base import BaseORMModel



class PurchaseProduct(BaseORMModel):
    __tablename__ = "purchase_products"

    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"), primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), primary_key=True)
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)

__all__ = ["PurchaseProduct"]
