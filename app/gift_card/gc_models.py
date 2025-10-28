from sqlalchemy import Column, Integer, String, DECIMAL, Date, Float,Boolean
from .gc_db import Base


class Promo(Base):
    __tablename__ = "giftcards"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, nullable=False)
    purchase_date = Column(Date, nullable=False)
    intial_balance = Column(Float, nullable=False)
    intial_balance = Column(Float, nullable=False)
    active = Column(Boolean, nullable=False, delfault=True)
    



