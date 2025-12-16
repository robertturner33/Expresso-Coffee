from sqlalchemy import  CheckConstraint, Float, ForeignKeyConstraint, Numeric, String, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.associationproxy import association_proxy, AssociationProxy
from .base import BaseORMModel, SecondaryORMTable
from .ingredient import Ingredient
from ..enums import DrinkTypeEnum

class DrinkIngredient(SecondaryORMTable):
    __tablename__  = 'drink_ingredients'
    id: Mapped[int] = mapped_column(ForeignKey("ingredients.id"), nullable=False, primary_key=True)
    drink_id: Mapped[int] = mapped_column(ForeignKey("drinks.id"), nullable=False, primary_key=True)
    quantity: Mapped[float] = mapped_column(Float(), nullable=False)
    ingredient: Mapped["Ingredient"] = relationship("Ingredient", foreign_keys=[id], lazy="joined", uselist=False)

    __table_args__ = (
        ForeignKeyConstraint(
            ['id'], ['ingredients.id'],
            name='fk_drink_ingredient_ingredient_id'
        ),
        ForeignKeyConstraint(
            ['drink_id'], ['drinks.id'],
            name='fk_drink_ingredient_drink_id'
        ),
        UniqueConstraint('id', 'drink_id', name='uq_drink_ingredient_ingredient_drink'),
    )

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
        cascade='all, delete-orphan',
        lazy='immediate',
        uselist=True,
        primaryjoin="Drink.id==DrinkIngredient.drink_id",
        foreign_keys=[DrinkIngredient.drink_id],
    )

    ingredients: AssociationProxy[list["Ingredient"]]  = association_proxy('ingredient_list', 'ingredient')
    __table_args__ = (
        CheckConstraint(
            type.in_([e.value for e in DrinkTypeEnum]),
            name="drink_type_constraint",
        ),
    )


__all__ = ['Drink', 'DrinkIngredient']

  