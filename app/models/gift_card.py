from sqlalchemy import Column, Integer, String, DECIMAL, Date, Float,Boolean
from .base import Base


class Gift_Card(Base):
    __tablename__ = "giftcards"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, nullable=False)
    purchase_date = Column(Date, nullable=False)
    initial_balance = Column(Float, nullable=False)
    remaining_balance = Column(Float, nullable=False)
    active = Column(Boolean, nullable=False, delfault=True)
    



