from datetime import datetime
from sqlalchemy import  Numeric, String, Boolean, func, DateTime, Table, Column, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel
from .ingredient import Ingredient

class Drink(BaseORMModel):
    __tablename__ = "drinks"
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String, nullable=True)
    type: Mapped[str] = mapped_column(String, nullable=False)
    production_cost: Mapped[float] = mapped_column(Numeric(12,2), nullable= False)
    mark_up_percentage: Mapped[float] = mapped_column(Numeric(5,2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    ingredients: Mapped[list['Ingredient']] = relationship(
        'Ingredient',
        secondary='drink_ingredients',
        uselist=True,
        lazy='immediate'
    )
__all__ = ['Drink']

  