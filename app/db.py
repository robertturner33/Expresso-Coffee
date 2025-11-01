from __future__ import annotations
import os
from contextlib import asynccontextmanager
from pydantic_settings import BaseSettings
from sqlalchemy import create_engine, text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv


load_dotenv()


# db config
class DBSettings(BaseSettings):
    def __init__(self):
        super().__init__()

    name: str
    user: str
    password: str
    server: str = "localhost"
    port: int = 5432
    async_driver: str = "asyncpg"
    admin_driver: str = "psycopg2"

    class Config:
        env_prefix = "DB_"

    @property
    def async_url(self) -> str:
        return f"postgresql+{self.async_driver}://{self.user}:{self.password}@{self.server}:{self.port}/{self.name}"

    def admin_url(self, database: str = "postgres") -> str:
        return f"postgresql+{self.admin_driver}://{self.user}:{self.password}@{self.server}:{self.port}/{database}"


# async manager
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
        async with self.session_factory() as session:
            try:
                yield session
            except SQLAlchemyError as e:
                await session.rollback()
                raise RuntimeError(f"Database error: {e}") from e
            finally:
                await session.close()

    @asynccontextmanager
    async def get_connection(self):
        async with self.engine.begin() as conn:
            yield conn
        await conn.close()


database_connector = DatabaseConnector()
