from dotenv import load_dotenv
import importlib, os
from fastapi import FastAPI
from .exception_handlers import exception_handlers

def create_app(env:  str | None =  None):
    env = env or ""
    load_env(env)
    from .routers import root_router
    app = FastAPI(title="FastAPI")
    app.exception_handlers.update(exception_handlers)
    app.include_router(root_router)
    return app


def load_env(env:str | None = None):
    environments_folder = f"{os.path.dirname(importlib.import_module('app').__path__[0])}/environments"
    if env:
        env_file = f".{env}.env"
    else:
        env_file = f".env"
    if os.path.exists((env_file := f"{environments_folder}/{env_file}" )):
        load_dotenv(env_file)
    else:
        raise FileNotFoundError(env_file)