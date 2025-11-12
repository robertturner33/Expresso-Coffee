from sqlalchemy import String, Float, Date
from .base import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column 
from datetime import date 
class PromoCode(BaseORMModel):
    __tablename__ = "promo_codes"

    name:Mapped[str] = mapped_column(String, nullable=False)
    description:Mapped[str] = mapped_column(String, nullable=False)
    type:Mapped[str] = mapped_column(String, nullable=False)
    amount:Mapped[float] = mapped_column(Float, nullable=False)
    start_date:Mapped[date] = mapped_column(Date, nullable=False)
    end_date:Mapped[date] = mapped_column(Date, nullable=False)
    minimum_purchase_amount:Mapped[float] = mapped_column(Float, nullable=False)



__all__ = ["PromoCode"]
