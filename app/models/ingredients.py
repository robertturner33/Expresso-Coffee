from sqlalchemy import Column, Integer, String, Boolean, Float
from .base import BaseORMModel


class Ingredient(BaseORMModel):
    __tablename__ = "ingredients"

    # id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    active = Column(Boolean, default=True)
    purchasing_cost = Column(Float)
    unit_amount = Column(Float)
    unit_of_measure = Column(String)
    allergens = Column(String)
