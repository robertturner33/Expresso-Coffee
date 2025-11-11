from sqlalchemy import Column, Integer, String, Float, Date
from .base import BaseORMModel


class PromoCode(BaseORMModel):
    __tablename__ = "promo_codes"

    # id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=False)
    type = Column(String(20), nullable=False)
    amount = Column(Float, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)


__all__ = ["PromoCode"]
