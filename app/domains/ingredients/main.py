# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db import get_db, engine, Base
from app.domains.ingredients.schemas import IngredientCreate, IngredientRead
from app.domains.ingredients.service import IngredientService

app = FastAPI(title="Ingredient API")

# Create tables at startup
Base.metadata.create_all(bind=engine)

@app.post("/ingredients/", response_model=IngredientRead)
def create_ingredient(
    ingredient: IngredientCreate, db: Session = Depends(get_db)
):
    service = IngredientService(db)
    try:
        return service.create_ingredient(ingredient)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/ingredients/", response_model=List[IngredientRead])
def list_ingredients(db: Session = Depends(get_db)):
    service = IngredientService(db)
    return service.list_ingredients()
