from datetime import datetime
from sqlalchemy import Computed, Integer, Numeric, String, Boolean, func, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel
from .drink_ingredient import DrinkIngredient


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

    # Relationship to ingredients via association object
    recipe_links: Mapped[list[DrinkIngredient]] = relationship(
        back_populates="drink",
        cascade="all, delete-orphan",
    )

    @property
    def ingredients(self) -> list[dict]:
        return [
            {"id": link.ingredient_id, "amount": link.amount, "unit": link.unit}
            for link in (self.recipe_links or [])
        ]

    @ingredients.setter
    def ingredients(self, items: list[dict]) -> None:
        self.recipe_links = [
            DrinkIngredient(
                ingredient_id=i["id"],
                amount=i["amount"],
                unit=i["unit"],
            )
            for i in (items or [])
        ]



__all__ = ['Drink']
