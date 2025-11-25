from sqlalchemy import CheckConstraint, String, Boolean, Float
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import mapped_column, Mapped
from .base import BaseORMModel
from ..enums import IngredientUnitEnum

class Ingredient(BaseORMModel):
    __tablename__ = "ingredients"

    
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean(), nullable=False, default=True)
    purchasing_cost: Mapped[float] = mapped_column(Float(), nullable=False)
    unit_amount: Mapped[float] = mapped_column(Float(), nullable=False)
    unit_of_measure: Mapped[IngredientUnitEnum]= mapped_column(String(), nullable=False)
    allergens: Mapped[list[str]] = mapped_column(JSONB, default=list, nullable=False)

    __table_args__ = (
        CheckConstraint(
            unit_of_measure.in_([e.value for e in IngredientUnitEnum]),
            name="ingredient_unit_constraint",
        ),
    )

__all__ = ['Ingredient']
