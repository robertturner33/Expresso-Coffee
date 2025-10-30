from __future__ import annotations
import os
from contextlib import asynccontextmanager
<<<<<<< HEAD
from typing import AsyncGenerator, Iterator # Added AsyncGenerator and Iterator
from pydantic_settings import BaseSettings
from sqlalchemy import create_engine, text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base # Need this for Base = declarative_base()
=======
from pydantic_settings import BaseSettings
from sqlalchemy import create_engine, text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
>>>>>>> d02366fd86b1371d139b205bc0326107af46145d
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv 


load_dotenv()

#db config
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

Base = declarative_base()

#base & db creation 
def ensure_database_exists(settings: DBSettings):
    engine = create_engine(settings.admin_url(), isolation_level="AUTOCOMMIT", future=True)
    try:
        with engine.connect() as conn:
            exists = conn.execute(text("SELECT 1 FROM pg_database WHERE datname = :name"),{"name": settings.name}).scalar()
            if not exists:
                conn.execute(text(f'CREATE DATABASE "{settings.name}"'))
    except Exception as e:
        raise RuntimeError(f"Failed to ensure database exists: {e}")
    finally:
        engine.dispose()
<<<<<<< HEAD

#async manager  
class DatabaseConnector:
    def __init__(self):
        self.settings = DBSettings()
        ensure_database_exists(self.settings)
        self.engine = create_async_engine(self.settings.async_url, echo=False, future=True)
        self.session_factory = async_sessionmaker(bind=self.engine, expire_on_commit=False, class_=AsyncSession)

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


database_connector = DatabaseConnector()

# 🟢 NEW: FastAPI dependency to provide the session
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields a production database session."""
    async with database_connector.get_session() as session:
        yield session
=======

#async manager  
class DatabaseConnector:
    def __init__(self):
        self.settings = DBSettings()
        ensure_database_exists(self.settings)
        self.engine = create_async_engine(self.settings.async_url, echo=False, future=True)
        self.session_factory = async_sessionmaker(bind=self.engine, expire_on_commit=False, class_=AsyncSession)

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


database_connector = DatabaseConnector()

>>>>>>> d02366fd86b1371d139b205bc0326107af46145d
