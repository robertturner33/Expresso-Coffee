from datetime import datetime
from sqlalchemy import Integer, Float, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel


class DrinkIngredient(BaseORMModel):
    __tablename__ = "drink_ingredients"

    drink_id: Mapped[int] = mapped_column(Integer, ForeignKey("drinks.id", ondelete="CASCADE"), nullable=False)
    ingredient_id: Mapped[int] = mapped_column(Integer, ForeignKey("ingredients.id", ondelete="CASCADE"), nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    unit: Mapped[str] = mapped_column(String(16), nullable=False)

    # Relationships
    drink: Mapped["Drink"] = relationship(back_populates="drink_ingredients")
    ingredient: Mapped["Ingredient"] = relationship(back_populates="drink_ingredients")


__all__ = ["DrinkIngredient"]
