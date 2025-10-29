from fastapi import FastAPI
from .domains.gift_card.gc_routes import router as gc_router

app = FastAPI(title="FastAPI Starter")
app.include_router(gc_router) 
