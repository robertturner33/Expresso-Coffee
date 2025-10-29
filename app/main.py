from fastapi import FastAPI
from app.db import engine, Base
from app.domains.drinks.routes import router as drink_router

app = FastAPI(title="Drink API")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(drink_router)
