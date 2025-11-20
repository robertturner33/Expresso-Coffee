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
    async_driver: str = Field(default="asyncpg")
    driver: str = Field(default="psycopg2")

    @property
    def async_url(self) -> str:
        return f"postgresql+{self.async_driver}://{self.user}:{self.password}@{self.server}:{self.port}/{self.name}"

    def url(self, database: str = "postgres") -> str:
        return f"postgresql+{self.driver}://{self.user}:{self.password}@{self.server}:{self.port}/{database}"


class DatabaseConnector:
    def __init__(self):
        self.settings = DBSettings()
        # Lazy-initialized engine and session factory. Initializing lazily
        # avoids binding to a DB URL at import time and allows callers to
        # configure environment variables first (useful for tests).
        self._engine = None
        self._session_factory = None

    def _ensure_engine(self):
        if self._engine is None:
            self._engine = create_async_engine(
                self.settings.async_url, echo=False, future=True
            )
            self._session_factory = async_sessionmaker(
                bind=self._engine, expire_on_commit=False, class_=AsyncSession
            )

    @asynccontextmanager
    async def get_session(self):
        self._ensure_engine()
        try:
            async with self._session_factory() as session:
                try:
                    yield session
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise ORMError(str(e))
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))

    @asynccontextmanager
    async def get_connection(self):
        self._ensure_engine()
        try:
            async with self._engine.begin() as conn:
                try:
                    yield conn
                except SQLAlchemyError as e:
                    await conn.rollback()
                    raise ORMError(str(e))
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))


database_connector = DatabaseConnector()
