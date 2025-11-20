"Application configuration module."
from fastapi import FastAPI

from .db import DatabaseConnector
from .exception_handlers import exception_handlers

def create_app(env:  str | None =  None):
    """
    Create FASTAPI application for provided environment.
    
    Args:
        env: (str | None): The environment name to load (default None).
    Raises:
        FileNotFoundError: If environment file does not exist.
    """
    env = env or ""
    if env:
        DatabaseConnector.initialize(env, ignore_initialized=True)
    from .routers import root_router
    app = FastAPI(title="FastAPI")
    app.include_router(root_router)
    app.exception_handlers.update(exception_handlers)
    return app