from __future__ import annotations
from contextlib import asynccontextmanager
from pydantic import Field
from pydantic_settings import BaseSettings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv

from .exceptions import DBConnectionError, ORMError

load_dotenv()


class DBSettings(BaseSettings):
    def __init__(self):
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
    def async_url(self) -> str:
        return f"postgresql+{self.async_driver}://{self.user}:{self.password}@{self.server}:{self.port}/{self.name}"

    def url(self, database: str = "postgres") -> str:
        return f"postgresql+{self.driver}://{self.user}:{self.password}@{self.server}:{self.port}/{database}"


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
                yield session
                # No need to close - context manager handles it
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))

    @asynccontextmanager
    async def get_connection(self):
        try:
            async with self.engine.begin() as conn:
                yield conn
                # No need to close or rollback - context manager handles it
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))

# Lazy initialization
_database_connector: DatabaseConnector | None = None

def get_database_connector() -> DatabaseConnector:
    global _database_connector
    if _database_connector is None:
        _database_connector = DatabaseConnector()
    return _database_connector

def reset_database_connector():
    """Reset the database connector instance. Useful for testing."""
    global _database_connector
    _database_connector = None

# Make it accessible as a module-level attribute
class _DatabaseConnectorProxy:
    def __getattr__(self, name):
        return getattr(get_database_connector(), name)

database_connector = _DatabaseConnectorProxy()
