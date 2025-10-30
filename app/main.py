from fastapi import FastAPI
from .routers import router as vendor_router
from app.routers.vendor import router as vendor_router

app = FastAPI(title="FastAPI Starter")
app.include_router(vendor_router)
