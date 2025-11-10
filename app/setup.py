from fastapi import FastAPI
from .routers import root_router
# from .exception_handler import exception_handlers

def create_app():
    app = FastAPI(title="FastAPI")
    # app.exception_handlers = exception_handlers #type: ignore
    app.include_router(root_router)
    return app
