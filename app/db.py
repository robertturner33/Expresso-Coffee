"""Databse Connector class module"""

from contextlib import asynccontextmanager, contextmanager
from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase
from sqlalchemy.exc import SQLAlchemyError, PendingRollbackError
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
    async_driver: str = Field(default="psycopg")
    sync_driver: str = Field(default="psycopg")

    @property
    def async_url(self) -> str:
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
    """Singleton-style asynchronous database connector.

    This class manages creation of an async SQLAlchemy engine and session factory.
    It must be initialized once before use, either by calling :meth:`initialize`
    explicitly or by providing an environment value to the constructor.

    Attributes:
        _instance (DatabaseConnector | None): Singleton instance reference.
        _engine (AsyncEngine): SQLAlchemy async engine instance.
        _session_factory (async_sessionmaker[AsyncSession]):
            Factory for async SQLAlchemy sessions.
        _initialized (bool): Tracks whether initialization has occurred.
    """

    _instance: "DatabaseConnector | None" = None
    sync_url: str
    async_url: str
    _sync_engine: Engine
    _async_engine: AsyncEngine
    _async_session_factory: async_sessionmaker[AsyncSession]
    _sync_session_factory: sessionmaker[Session]
    _initialized = False

    def __new__(cls) -> "DatabaseConnector":
        """Ensures a single instance is created.

        Returns:
            DatabaseConnector: Existing or newly created singleton instance.
        """
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, env: str | None = None):
        """Optionally initializes the database connector.

        Args:
            env (str | None): Optional environment name to load variables from.

        Notes:
            Initialization errors are intentionally suppressed to avoid
            constructor-level failures. Explicit calls to :meth:`initialize`
            should be used when strict behavior is required.
        """
        if not self._initialized and env is not None:
            try:
                self.initialize(env)
            except Exception:
                pass

    @classmethod
    def initialize(cls, env: str | None = None, ignore_initialized: bool = False):
        """Initializes the engine and session factory.

        This method must be called before using :meth:`get_session`
        or :meth:`get_connection`.

        Args:
            env (str | None): Optional environment specifier. If provided,
                environment variables will be loaded via `load_app_env`.

        Raises:
            RuntimeError: If initialization has already occurred.
            EnvironmentError: If environment variables are missing and no
                environment name is provided.
            ValidationError: If Pydantic cannot validate the DB settings.
        """
        if cls._initialized:
            if ignore_initialized:
                return cls
            raise RuntimeError("DatabaseConnector (or instance) already inititalized.")
        load_app_env(env)

        try:
            settings = DBSettings()
        except ValidationError as e:
            if not env:
                raise EnvironmentError(
                    "Environment parameter not provided and environment is not configured."
                )
            else:
                raise e
        cls.sync_engine = create_engine(
            url=settings.sync_url, echo=False, pool_pre_ping=True
        )
        cls._async_engine = create_async_engine(
            url=settings.async_url, echo=False, pool_pre_ping=True
        )
        cls._sync_session_factory = sessionmaker(
            bind=cls.sync_engine, expire_on_commit=False
        )
        cls._async_session_factory = async_sessionmaker(
            bind=cls._async_engine, expire_on_commit=False, class_=AsyncSession
        )
        cls._initialized = True
        cls.sync_url = settings.sync_url
        cls.async_url = settings.async_url
        return cls

    @staticmethod
    def _throw_if_not_init():
        """Raises an error if the connector has not been initialized.

        Raises:
            RuntimeError: If :meth:`initialize` has not been called.
        """
        if not DatabaseConnector._initialized:
            raise RuntimeError(
                "DatabaseConnector (or instance) has not been inititalized.\n "
                "To fix either:\n"
                "- Load environment with appropriate variables before instanciating\n"
                "- Provide environment to constructor or\n"
                "- Call 'intitilize' method before any other operations (only once on an instance)\n"
            )

    @classmethod
    @asynccontextmanager
    async def get_async_session(cls):
        """Context manager yielding an asynchronous SQLAlchemy session.

        Yields:
            AsyncSession: A managed SQLAlchemy async session.

        Raises:
            ORMError: If a SQLAlchemy error occurs inside the session context.
            DBConnectionError: If a session cannot be created.
        """
        DatabaseConnector._throw_if_not_init()
        try:
            async with cls._async_session_factory() as session:
                try:
                    yield session
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise ORMError(str(e))
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))

    @classmethod
    @asynccontextmanager
    async def get_session(cls):
        """Backward-compatible alias for `get_async_session`.

        Some repositories call `get_session()`; provide this wrapper so both
        old and new code can use the same API.
        """
        async with cls.get_async_session() as session:
            try:
                try:
                    yield session
                except SQLAlchemyError as e:
                    await session.rollback()
                    raise ORMError(str(e))
            except SQLAlchemyError as e:
                raise DBConnectionError(str(e))

    @classmethod
    @asynccontextmanager
    async def get_aysnc_connection(cls):
        """Context manager yielding a raw asynchronous DB connection.

        Yields:
            AsyncConnection: The SQLAlchemy async connection.

        Raises:
            ORMError: If a SQLAlchemy error occurs while executing queries.
            DBConnectionError: If a connection cannot be created.
        """
        cls._throw_if_not_init()
        try:
            async with cls._async_engine.begin() as conn:
                try:
                    yield conn
                except SQLAlchemyError as e:
                    raise ORMError(str(e))
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))

    @classmethod
    @contextmanager
    def get_sync_connection(cls):
        """Context manager yielding a raw synchronous DB connection.

        Yields:
            Connection: The SQLAlchemy sync connection.

        Raises:
            ORMError: If a SQLAlchemy error occurs while executing queries.
            DBConnectionError: If a connection cannot be created.
        """
        DatabaseConnector._throw_if_not_init()
        try:
            with cls._sync_engine.begin() as conn:
                try:
                    yield conn
                except SQLAlchemyError as e:
                    raise ORMError(str(e))
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))

    @classmethod
    @contextmanager
    def get_sync_session(cls):
        """Context manager yielding a synchronous SQLAlchemy session.

        Yields:
            Session: A managed SQLAlchemy sync session.

        Raises:
            ORMError: If a SQLAlchemy error occurs inside the session context.
            DBConnectionError: If a session cannot be created.
        """
        DatabaseConnector._throw_if_not_init()
        try:
            with cls._sync_session_factory() as session:
                try:
                    yield session
                except SQLAlchemyError as e:
                    raise ORMError(str(e._message))
        except SQLAlchemyError as e:
            raise DBConnectionError(str(e))

    def ensure_tables(self, base_model: type[DeclarativeBase]):
        """Ensure all tables for the provided base model exist in the database."""
        DatabaseConnector._throw_if_not_init()
        with self.get_sync_connection() as conn:
            base_model.metadata.create_all(bind=conn)

        

database_connector = DatabaseConnector()
