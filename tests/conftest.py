import sys
from httpx import AsyncClient, ASGITransport
import pytest
from app.models import BaseORMModel
import asyncio
from app.setup import create_app
from app.db import DatabaseConnector

if sys.platform.startswith("win"):
    from asyncio import WindowsSelectorEventLoopPolicy
    asyncio.set_event_loop_policy(WindowsSelectorEventLoopPolicy())
    
@pytest.fixture(scope="session", autouse=True)
def anyio_backend():
    """Provide the AnyIO backend for test execution.

    This fixture tells pytest-anyio to use the ``asyncio`` event loop
    implementation for running asynchronous tests. It is automatically used
    for the entire test session.

    Returns:
        str: The name of the backend to use (``"asyncio"``).
    """
    return "asyncio"


@pytest.fixture(scope="session", autouse=True)
def event_loop():
    """Create a dedicated asyncio event loop for the test session.

    This fixture replaces pytest's default function-scoped event loop with a
    session-scoped loop. It ensures asynchronous tests and async database
    setup share the same loop throughout the test run.

    Yields:
        asyncio.AbstractEventLoop: A newly created event loop instance.

    Lifecycle:
        - Setup: Creates a new event loop.
        - Teardown: Closes the event loop at the end of the session.
    """
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session", autouse=True)
async def prepare_db():
    """Create and destroy the database schema for the entire test session.

    This fixture initializes the database before any tests run by creating
    all SQLAlchemy models defined in ``BaseORMModel.metadata``. After the
    session ends, it drops all tables to ensure a clean shutdown.

    Yields:
        None: The fixture yields control once the database is ready.

    Lifecycle:
        - Setup: Connects to the database and runs ``create_all``.
        - Teardown: Connects again and runs ``drop_all``.
    """
    DatabaseConnector.initialize('test')
    async with DatabaseConnector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.create_all)
    yield

    async with DatabaseConnector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.drop_all)


@pytest.fixture
async def async_client():
    """Provide an asynchronous HTTP client for FastAPI application tests.

    This fixture creates an ``AsyncClient`` bound to the test instance of the
    FastAPI app. It allows sending requests to routes via an in-memory
    transport (no actual network I/O).

    Yields:
        AsyncClient: A context-managed HTTP client configured with the test app.
    """
    asgi_app = ASGITransport(create_app('test'))
    async with AsyncClient(transport=asgi_app, base_url="http://test") as aclient:
        yield aclient
