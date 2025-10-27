from fastapi import FastAPI
from .routes import router as customer_router
from app.product.router import router as product_router

app = FastAPI(title="FastAPI Starter")
app.include_router(customer_router)
app.include_router(product_router)
