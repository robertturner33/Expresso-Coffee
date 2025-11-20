# app/setup.py
import importlib
import os
from fastapi import FastAPI
from .exception_handlers import exception_handlers
from .db import database_connector


def load_env(env: str | None = None):
    environments_folder = (
        f"{os.path.dirname(importlib.import_module('app').__path__[0])}/.envs"
    )
    env_file = f".{env}.env" if env else ".env"
    env_path = os.path.join(environments_folder, env_file)
    if os.path.exists(env_path):
        from dotenv import load_dotenv

        load_dotenv(env_path)
    else:
        raise FileNotFoundError(env_path)


def create_app(env: str | None = None) -> FastAPI:
    # 1️⃣ Load environment variables
    load_env(env)

    # 2️⃣ Initialize database connector before using any DB code
    database_connector.initialize()

    # 3️⃣ Import routers AFTER initialization
    from .routers import root_router

    # 4️⃣ Create FastAPI app
    app = FastAPI(title="FastAPI")
    app.exception_handlers.update(exception_handlers)
    app.include_router(root_router)

    return app
