from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime
from sqlalchemy.sql import func
from .base import BaseORMModel


class Ingredient(BaseORMModel):
    __tablename__ = "ingredients"

    name = Column(String(100), unique=True, nullable=False)
    active = Column(Boolean, nullable=False, default=True)
    purchasing_cost = Column(Float, nullable=False)
    unit_amount = Column(Float, nullable=False)
    unit_of_measure = Column(String, nullable=False)
    allergens = Column(String)


__all__ = ['Ingredient']
