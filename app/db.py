"""Databse Connector class module"""

from contextlib import asynccontextmanager, contextmanager
from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase
from sqlalchemy.exc import SQLAlchemyError
from app.utils.load_env import load_app_env

from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
    AsyncEngine,
)
from .exceptions import DBConnectionError, ORMError

import asyncio, platform

if platform.system() == "Windows":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())


class DBSettings(BaseSettings):
    """Application database settings loaded from environment variables.

    Attributes:
        name (str): The target database name.
        user (str): Database user account name.
        password (str): Password for the database user.
        server (str): Hostname or IP of the PostgreSQL server. Defaults to "localhost".
        port (int): TCP port of the PostgreSQL server. Defaults to 5432.
    """

    def __init__(self):
        """Initializes DBSettings by loading environment variables."""
        super().__init__()

    model_config = {"env_prefix": "DB_"}

    name: str = Field()
    user: str = Field()
    password: str = Field()
    server: str = Field(default="localhost")
    port: int = Field(default=5432)
    async_driver: str = Field(default='asyncpg')
    driver: str = Field(default='psycopg2')

    @property
    def async_url(self, database: str = "postgres") -> str:
        """Construct a SQLAlchemy URL using psycopg (async-capable).

        Args:
            database (str, optional): Database name to connect to.
                Defaults to "postgres".

        Returns:
            str: The constructed PostgreSQL SQLAlchemy connection URL.
        """
        return f"postgresql+{self.async_driver}://{self.user}:{self.password}@{self.server}:{self.port}/{self.name}"

    @property
    def sync_url(self) -> str:
        """Construct a SQLAlchemy URL using psycopg (sync).

        Args:
            database (str, optional): Database name to connect to.
                Defaults to "postgres".

        Returns:
            str: The constructed PostgreSQL SQLAlchemy connection URL.
        """
        return f"postgresql+{self.sync_driver}://{self.user}:{self.password}@{self.server}:{self.port}/{self.name}"


class DatabaseConnector:
    def __init__(self):
        self.settings = DBSettings()
        self.engine = create_async_engine(
            self.settings.async_url, echo=False, future=True
        )
        self.session_factory = async_sessionmaker(
            bind=self.engine, expire_on_commit=False, class_=AsyncSession
        )

    @asynccontextmanager
    async def get_session(self):
        try:
            async with self.session_factory() as session:
                try:
                    yield session
                    await session.close()
                except SQLAlchemyError as e:
                    raise ORMError(str(e))
        except SQLAlchemyError:
            raise DBConnectionError(str(e))

    @classmethod
    @asynccontextmanager
    async def get_connection(self):
        try:
            async with self.engine.begin() as conn:
                try:
                    yield conn
                    await conn.close()
                except SQLAlchemyError as e:
                    raise ORMError(str(e))
        except SQLAlchemyError:
            raise DBConnectionError(str(e))

database_connector = DatabaseConnector()
