# test/conftest.py
from __future__ import annotations
import anyio
import pytest
from dotenv import load_dotenv
from starlette.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

load_dotenv()

from app.db import Base, DBSettings, ensure_database_exists
import app.product.model  
from app.main import app
from app import db as db_module 


async def _prepare_db(async_url: str):
    """Drop/create all tables on the given async engine URL."""
    engine = create_async_engine(async_url, echo=False, future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()


@pytest.fixture()
def _test_db_url() -> str:
    """Build a per-test DB URL pointing at <DB_NAME>_test; ensure the DB exists."""
    base = DBSettings()
    test = DBSettings(
        name=f"{base.name}_test",
        user=base.user,
        password=base.password,
        server=base.server,
        port=base.port,
        async_driver=base.async_driver,
        admin_driver=base.admin_driver,
    )
    ensure_database_exists(test)
    return test.async_url


@pytest.fixture()
def client(_test_db_url):
    """
    Per-test TestClient.
    We create a brand-new engine/sessionmaker bound to THIS test's loop
    and override get_session to yield sessions from it.
    """
    async def _override_dep_gen():
        engine = create_async_engine(_test_db_url, echo=False, future=True)
        session_factory = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)
        try:
            async with session_factory() as session:
                yield session
        finally:
            await engine.dispose()

    
    anyio.run(_prepare_db, _test_db_url)

    app.dependency_overrides[db_module.get_session] = _override_dep_gen
    with TestClient(app) as c:
        yield c

    app.dependency_overrides.clear()
