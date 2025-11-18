from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .base import BaseORMModel


class Ingredient(BaseORMModel):
    __tablename__ = "ingredients"

    name = Column(String(100), unique=True, nullable=False)
    active = Column(Boolean, nullable=False, default=True)
    purchasing_cost = Column(Float, nullable=False)
    unit_amount = Column(Float, nullable=False)
    unit_of_measure = Column(String, nullable=False)
    allergens = Column(String)

    # Backref to drinks association entries
    drink_ingredients = relationship("DrinkIngredient", back_populates="ingredient")


__all__ = ['Ingredient']
