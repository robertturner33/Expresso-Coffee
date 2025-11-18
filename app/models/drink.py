from datetime import datetime
from sqlalchemy import Computed, Integer, Numeric, String, Boolean, func, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from .base import BaseORMModel
import json


class Drink(BaseORMModel):
    __tablename__ = "drinks"

    # id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String, nullable=True)
    _ingredients: Mapped[str] = mapped_column('ingredients', String, nullable=True)
    type: Mapped[str] = mapped_column(String, nullable=False)
    production_cost: Mapped[float] = mapped_column(Numeric(12,2), nullable= False)
    mark_up_percentage: Mapped[float] = mapped_column(Numeric(5,2), nullable=False)
    sale_price: Mapped[float] = mapped_column(Numeric(12, 2),Computed("(production_cost * (1 + (mark_up_percentage / 100.0)))", persisted=True),nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)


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


__all__ = ['Drink']
