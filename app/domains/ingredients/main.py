# app/main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .db import get_db, engine, Base
from .schemas import IngredientCreate, IngredientRead
from .services.ingredient_service import IngredientService

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

@app.post("/ingredients/", response_model=IngredientRead)
def create_ingredient(ingredient: IngredientCreate, db: Session = Depends(get_db)):
    service = IngredientService(db)
    try:
        return service.create_ingredient(ingredient)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/ingredients/", response_model=list[IngredientRead])
def list_ingredients(db: Session = Depends(get_db)):
    service = IngredientService(db)
    return service.list_ingredients()