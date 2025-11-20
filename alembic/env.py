from __future__ import annotations
import asyncio
from calendar import c
from logging.config import fileConfig
from alembic import context
from sqlalchemy.engine import Connection
from app.models import BaseORMModel
from app.db import DatabaseConnector
import os

# Allow selecting the target environment for Alembic via the APP_ENV env var.
# Example: set APP_ENV=dev before running `alembic upgrade head`.
env = os.getenv("APP_ENV", "prod")
DatabaseConnector.initialize(env)
config = context.config


target_metadata = BaseORMModel.metadata

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


def do_run_migrations(connection: Connection) -> None:
    """Actual migration runner when a connection is present."""
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
        compare_server_default=True,
    )
    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online() -> None:
    """Create async engine/connection and run migrations."""
    async with DatabaseConnector.get_aysnc_connection() as conn:
        await conn.run_sync(do_run_migrations)


def run_migrations_offline() -> None:
    with DatabaseConnector.get_sync_connection() as conn:
        do_run_migrations(conn)


if context.is_offline_mode():
    print("Running migrations in offline mode")
    run_migrations_offline()
else:
    print(f"Running migrations online")
    asyncio.run(run_migrations_online())
