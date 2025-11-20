"""Enviironment utils module"""

import importlib
import os

from dotenv import load_dotenv


def load_app_env(env: str | None = None):
    """
    Loads environment from environments folder. defaults ot .env file.

    Args:
        env: (str | None): The environment name to load.
    Raises:
        FileNotFoundError: If environment file does not exist.
    """
    environments_folder = (
        f"{os.path.dirname(importlib.import_module('app').__path__[0])}/.envs"
    )
    if env:
        env_file = f".{env}.env"
    else:
        env_file = f".env"
    if os.path.exists((env_file := f"{environments_folder}/{env_file}")):
        load_dotenv(env_file)
    else:
        raise FileNotFoundError(env_file)
