from datetime import datetime
from sqlalchemy import Numeric, String, Boolean, func, DateTime, Integer, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel
from typing import List


class Drink(BaseORMModel):
    __tablename__ = "drinks"

    # id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String, nullable=True)
    type: Mapped[str] = mapped_column(String, nullable=False)
    production_cost: Mapped[float] = mapped_column(Numeric(12,2), nullable= False)
    mark_up_percentage: Mapped[float] = mapped_column(Numeric(5,2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Association relationship to ingredients via drink_ingredients table
    drink_ingredients: Mapped[List["DrinkIngredient"]] = relationship(
        back_populates="drink", cascade="all, delete-orphan"
    )

    # Expose ingredients in the shape expected by schemas (id, amount, unit)
    @property
    def ingredients(self):
        if not hasattr(self, "drink_ingredients") or self.drink_ingredients is None:
            return []
        return [
            {"id": di.ingredient_id, "amount": di.amount, "unit": di.unit}
            for di in self.drink_ingredients
        ]



__all__ = ['Drink']
