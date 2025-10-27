from fastapi import FastAPI
from app.db import engine, Base
from app.domains.ingredients.routes import router as ingredient_router

app = FastAPI(title="Ingredient API")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)

app.include_router(ingredient_router)
