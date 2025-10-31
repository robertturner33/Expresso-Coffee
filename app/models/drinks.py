from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Enum, Computed
from sqlalchemy.orm import relationship
from sqlalchemy.ext.hybrid import hybrid_property
from typing import List
from app.db import Base

class DrinkIngredient(Base):
    __tablename__ = "drink_ingredients"

    drink_id = Column(Integer, ForeignKey("drinks.id"), primary_key=True)
    ingredient_id = Column(Integer, ForeignKey("ingredients.id"), primary_key=True)
    amount = Column(Float, nullable=False)
    unit = Column(String, nullable=False)

class Drink(Base):
    __tablename__ = "drinks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    active = Column(Boolean, default=True)
    name = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=True)
    type = Column(String, nullable=False)  # coffee, tea, soda, etc.
    production_cost = Column(Float, nullable=False)
    markup_percentage = Column(Float, nullable=False)
    
    # Relationship with ingredients through association table
    ingredients = relationship("DrinkIngredient", backref="drink")

    @hybrid_property
    def sale_price(self) -> float:
        """Calculate sale price based on production cost and markup percentage"""
        return self.production_cost + (self.production_cost * (self.markup_percentage / 100))
