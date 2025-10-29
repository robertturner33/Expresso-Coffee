from fastapi import FastAPI
from .domains.create_vendor.vendor_routes import router as customer_router
from .db import engine, Base

app = FastAPI(title="FastAPI Starter")
app.include_router(customer_router)
