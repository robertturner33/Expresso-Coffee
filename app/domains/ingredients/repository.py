# app/repositories/ingredient_repository.py
from sqlalchemy.orm import Session
from app.domains.ingredients.models import Ingredient
from app.domains.ingredients.schemas import IngredientCreate

from typing import List, Optional

class IngredientRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, ingredient_id: int) -> Optional[Ingredient]:
        return self.db.query(Ingredient).filter(Ingredient.id == ingredient_id).first()

    def get_by_name(self, name: str) -> Optional[Ingredient]:
        return self.db.query(Ingredient).filter(Ingredient.name == name).first()

    def create(self, ingredient: IngredientCreate) -> Ingredient:
        db_ingredient = Ingredient(**ingredient.dict())
        self.db.add(db_ingredient)
        self.db.commit()
        self.db.refresh(db_ingredient)
        return db_ingredient

    def list_all(self) -> List[Ingredient]:
        return self.db.query(Ingredient).all()