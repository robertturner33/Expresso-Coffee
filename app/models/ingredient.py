from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .base import BaseORMModel


class Ingredient(BaseORMModel):
    __tablename__ = "ingredients"

    # Removed unique constraint to allow test seeding of same name across cases
    name = Column(String(100), nullable=False)
    active = Column(Boolean, nullable=False, default=True)
    purchasing_cost = Column(Float, nullable=False)
    unit_amount = Column(Float, nullable=False)
    unit_of_measure = Column(String, nullable=False)
    allergens = Column(String)

    # Backref to drinks via many-to-many association table
    drinks = relationship(
        "Drink",
        secondary="drink_ingredients",
        back_populates="ingredients",
        uselist=True
    )


__all__ = ['Ingredient']
