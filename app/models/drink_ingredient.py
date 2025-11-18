from sqlalchemy import Integer, Float, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel


class DrinkIngredient(BaseORMModel):
    __tablename__ = "drink_ingredients"

    drink_id: Mapped[int] = mapped_column(Integer, ForeignKey("drinks.id", ondelete="CASCADE"), nullable=False)
    ingredient_id: Mapped[int] = mapped_column(Integer, ForeignKey("ingredients.id", ondelete="CASCADE"), nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    unit: Mapped[str] = mapped_column(String(16), nullable=False)

    drink: Mapped["Drink"] = relationship(back_populates="recipe_links")
    ingredient: Mapped["Ingredient"] = relationship()

    __table_args__ = (
        UniqueConstraint("drink_id", "ingredient_id", name="uq_drink_ingredient"),
    )


__all__ = ["DrinkIngredient"]
