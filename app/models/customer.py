from sqlalchemy import Column, Integer, String, Boolean, Numeric
from app.models import BaseORMModel


class Customer(BaseORMModel):
    __tablename__ = "customers"

    # id = Column(Integer, primary_key=True, index=True)
    active = Column(Boolean, default=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, index=True, nullable=False)
    lifetime_spent = Column(Numeric(10, 2), default=0.00, nullable=False)
