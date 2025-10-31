from sqlalchemy import Column, Integer, String, Float, Boolean
from .base import BaseORMModel

class Drink(BaseORMModel):
    __tablename__ = "drinks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    active = Column(Boolean, default=True)
    name = Column(String, nullable=False, unique=True)
    price = Column(Float, nullable=False)
    size = Column(String, nullable=False)  # e.g., "small", "medium", "large"
    ingredients = Column(String, nullable=True)  # comma-separated list
