from sqlalchemy import Column, Integer, String, Float, TIMESTAMP
from .base import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column 
from datetime import datetime
class PromoCode(BaseORMModel):
    __tablename__ = "promo_codes"

    name:Mapped[str] = mapped_column(String(25), nullable=False)
    description:Mapped[str] = mapped_column(String(75), nullable=False)
    type:Mapped[str] = mapped_column(String, nullable=False)
    amount:Mapped[float] = mapped_column(Float, nullable=False)
    start_date:Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
    end_date:Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
    minimum_purchase_amount:Mapped[float] = mapped_column(Float, nullable=False)



__all__ = ["PromoCode"]
