from sqlalchemy import Column, Integer, String, Float, Date
from .base import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column 


class PromoCode(BaseORMModel):
    __tablename__ = "promo_codes"

    id:Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name:Mapped[str] = mapped_column(String, nullable=False)
    description:Mapped[str] = mapped_column(String, nullable=False)
    type:Mapped[str] = mapped_column(String(20), nullable=False)
    amount:Mapped[float] = mapped_column(Float, nullable=False)
    start_date:Mapped[Date] = mapped_column(Date, nullable=False)
    end_date:Mapped[Date] = mapped_column(Date, nullable=False)



__all__ = ["PromoCode"]
