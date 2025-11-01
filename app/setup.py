from fastapi import FastAPI
from .routers import root_router


def create_app():
    app = FastAPI(title="FastAPI")
    app.include_router(root_router)
    return app
