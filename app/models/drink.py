from sqlalchemy import  CheckConstraint, Float, Numeric, String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import BaseORMModel, SecondaryORMTable
from .ingredient import Ingredient
from ..enums import DrinkTypeEnum

class Drink(BaseORMModel):
    __tablename__ = "drinks"
    active: Mapped[bool] = mapped_column(Boolean(), default=True)
    name: Mapped[str] = mapped_column(String(), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(String(), nullable=True)
    type: Mapped[DrinkTypeEnum] = mapped_column(String(), nullable=False)
    production_cost: Mapped[float] = mapped_column(Numeric(12,2), nullable= False)
    mark_up_percentage: Mapped[float] = mapped_column(Numeric(5,2), nullable=False)
    ingredient_list: Mapped[list['DrinkIngredient']] = relationship(
        'DrinkIngredient',
        back_populates='drink',
        cascade='all, delete-orphan',
        lazy='immediate',
        overlaps='drinks,ingredients'
    )
    ingredients: Mapped[list['Ingredient']] = relationship(
        secondary='drink_ingredients',
        back_populates='drinks',
        cascade='all, delete-orphan',
        lazy='immediate',
        viewonly=True,
        overlaps='ingredient_list'
    )

    __table_args__ = (
        CheckConstraint(
            type.in_([e.value for e in DrinkTypeEnum]),
            name="check_product_type_valid",
        ),
    )

class DrinkIngredient(SecondaryORMTable):
    __tablename__  = 'drink_ingredients'
    
    drink_id: Mapped[int] = mapped_column(ForeignKey("drinks.id"), primary_key=True, nullable=False)
    ingredient_id: Mapped[int] = mapped_column(ForeignKey("ingredients.id"), primary_key=True, nullable=False)
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)
    unit: Mapped[str] = mapped_column(String(16), nullable=False)
    
    drink: Mapped['Drink'] = relationship('Drink', back_populates='ingredient_list', overlaps='drinks,ingredients')
        
__all__ = ['Drink', 'DrinkIngredient']

  