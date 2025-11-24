from sqlalchemy import ForeignKey, Float, Integer
from sqlalchemy.orm import mapped_column, Mapped
from .base import BaseORMModel
class DrinkIngredientsAssociation(BaseORMModel):
    __tablename__  = 'drink_ingredients'
    
    drink_id: Mapped[int] = mapped_column(ForeignKey("drinks.id"), nullable=False)
    ingredient_id: Mapped[int] = mapped_column(ForeignKey("ingredients.id"))
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)