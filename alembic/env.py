from __future__ import annotations
import asyncio
import os
import sys
from logging.config import fileConfig
from alembic import context
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from app.db import DBSettings
from app.models import Base


sys.path.append(os.path.dirname(os.path.dirname(__file__)))
 

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


target_metadata = Base.metadata
settings = DBSettings()
ASYNC_DB_URL = settings.async_url  


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    context.configure(url=ASYNC_DB_URL,target_metadata=target_metadata,literal_binds=True,compare_type=True,compare_server_default=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

def do_run_migrations(connection: Connection) -> None:
    """Actual migration runner when a connection is present."""
    context.configure(connection=connection,target_metadata=target_metadata,compare_type=True,compare_server_default=True,)
    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Create async engine/connection and run migrations."""
    connectable: AsyncEngine = create_async_engine(ASYNC_DB_URL,poolclass=pool.NullPool,future=True)

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Dispatch to async runner."""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
