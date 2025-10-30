from typing import Optional
from app.schemas.base import ModelCreateSchema, ModelReadSchemaWithID

# --- Base Schema ---

class IngredientBase(ModelCreateSchema):
    name: str
    active: bool = True
    purchasing_cost: float
    unit_amount: float
    unit_of_measure: str
    allergens: Optional[str] = None

# --- Create Schema ---

class IngredientCreate(IngredientBase):
    """Schema for creating a new ingredient."""
    pass

# --- Read Schema ---

class IngredientRead(IngredientBase, ModelReadSchemaWithID):
    """Schema for reading an existing ingredient."""
    pass