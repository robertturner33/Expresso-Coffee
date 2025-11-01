from fastapi import FastAPI
from .routers import root_router
from app.models import Vendor, Address, Contact


def create_app():
    app = FastAPI(title="FastAPI")
    app.include_router(root_router)
    return app
