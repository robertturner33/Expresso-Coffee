from sqlalchemy import Column, Integer, String, Float, TIMESTAMP
from .base import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column 
from datetime import datetime
class PromoCode(BaseORMModel):
    __tablename__ = "promo_codes"

    # id:Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name:Mapped[str] = mapped_column(String, nullable=False)
    description:Mapped[str] = mapped_column(String, nullable=False)
    type:Mapped[str] = mapped_column(String(20), nullable=False)
    amount:Mapped[float] = mapped_column(Float, nullable=False)
    start_date:Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
    end_date:Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)



__all__ = ["PromoCode"]
