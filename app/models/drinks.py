from sqlalchemy import Column, Integer, String, Float, Boolean
from .base import BaseORMModel
import json


class Drink(BaseORMModel):
    __tablename__ = "drinks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    active = Column(Boolean, default=True)
    name = Column(String, nullable=False, unique=True)
    description = Column(String, nullable=True)
    # store ingredients as JSON string in the DB (column name 'ingredients'), expose as Python list via property
    _ingredients = Column('ingredients', String, nullable=True)
    type = Column(String, nullable=False)
    production_cost = Column(Float, nullable=False)
    mark_up_percentage = Column(Float, nullable=False)
    sale_price = Column(Float, nullable=True)

    # helper property to get/set ingredients as Python list/dict rather than raw JSON string
    @property
    def ingredients(self):
        val = getattr(self, "_ingredients", None)
        if not val:
            return None
        try:
            return json.loads(val)
        except Exception:
            return None

    @ingredients.setter
    def ingredients(self, value):
        if value is None:
            setattr(self, "_ingredients", None)
        else:
            setattr(self, "_ingredients", json.dumps(value))
