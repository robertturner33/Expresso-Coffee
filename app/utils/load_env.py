"""Enviironment utils module"""
import importlib
import os

from dotenv import load_dotenv


def load_app_env(env:str | None):
    """
    Loads environment from environments folder. defaults ot .env file.
    
    Args:
        env: (str | None): The environment name to load. Defaults to 'dev'.
    Raises:
        FileNotFoundError: If environment file does not exist.
    """
    environments_folder = f"{os.path.dirname(importlib.import_module('app').__path__[0])}/.envs"
    if env is None:
        env = "dev"
    env_file = ".env" if env == "prod" else f".{env}.env"
    print(f"Loading environment file: {env_file}")
    if os.path.exists((env_file := f"{environments_folder}/{env_file}" )):
        load_dotenv(env_file)
    else:
        raise FileNotFoundError(env_file)
