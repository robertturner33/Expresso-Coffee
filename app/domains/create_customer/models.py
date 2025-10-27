from sqlalchemy import Column, Integer, String, Boolean, Numeric
from .db import Base


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    active = Column(Boolean, server_default="TRUE", nullable=False)
    firstname = Column(String, nullable=False)
    lastname = Column(String, nullable=False)
    email = Column(String, index=True, nullable=False)
    lifetime_spent = Column(Numeric(10, 2), nullable=False)
