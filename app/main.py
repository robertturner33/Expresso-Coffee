from fastapi import FastAPI
from .routes import router as customer_router
from app.purchase.router import router as purchase_router

app = FastAPI(title="FastAPI Starter")
app.include_router(customer_router)
app.include_router(purchase_router)
