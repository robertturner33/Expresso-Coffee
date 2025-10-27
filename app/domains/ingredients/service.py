# app/services/ingredient_service.py
from sqlalchemy.orm import Session
from ..repositories.ingredient_repository import IngredientRepository
from ..schemas import IngredientCreate
from ..models import Ingredient
from typing import List

class IngredientService:
    def __init__(self, db: Session):
        self.repo = IngredientRepository(db)

    def create_ingredient(self, ingredient_data: IngredientCreate) -> Ingredient:
        # Optional: prevent duplicates
        existing = self.repo.get_by_name(ingredient_data.name)
        if existing:
            raise ValueError(f"Ingredient '{ingredient_data.name}' already exists.")
        return self.repo.create(ingredient_data)

    def list_ingredients(self) -> List[Ingredient]:
        return self.repo.list_all()

    def get_ingredient(self, ingredient_id: int) -> Ingredient:
        ingredient = self.repo.get_by_id(ingredient_id)
        if not ingredient:
            raise ValueError(f"Ingredient with id {ingredient_id} not found.")
        return ingredient