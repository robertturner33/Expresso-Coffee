from fastapi import FastAPI
from .routes import router as customer_router

app = FastAPI(title="FastAPI Starter")
app.include_router(customer_router)
