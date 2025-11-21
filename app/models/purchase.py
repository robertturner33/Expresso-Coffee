from sqlalchemy import Integer, Float, String, DateTime, JSON, func
from sqlalchemy.orm import Mapped, mapped_column
from .base import BaseORMModel


class Purchase(BaseORMModel):
    __tablename__ = "purchases"

    # id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    customer_id: Mapped[int] = mapped_column(Integer, nullable=False)
    promo_code_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    purchase_date: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    purchase_total: Mapped[float] = mapped_column(Float, nullable=False)
    products: Mapped[list] = mapped_column(JSON, nullable=False)
    payment_method: Mapped[str] = mapped_column(String(30), nullable=False)


__all__ = ['Purchase']
