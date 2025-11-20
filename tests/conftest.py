from httpx import AsyncClient
import pytest
from app.models import BaseORMModel

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="function", autouse=True)
async def prepare_db():
    # Load environment first
    from app.setup import load_env
    load_env('test')
    
    # Reset any existing database connector to ensure fresh connection
    from app.db import reset_database_connector
    reset_database_connector()
    
    from app.db import database_connector
    # Import all models to ensure they're registered with metadata
    import app.models.customer
    import app.models.drink
    import app.models.drink_ingredient
    import app.models.ingredient
    import app.models.product
    import app.models.promo_code
    import app.models.purchase
    import app.models.gift_card
    import app.models.vendor

    """Drop/create all tables on the given async engine URL."""
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.create_all)
    yield
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.drop_all)


@pytest.fixture(scope="function")
async def async_client(prepare_db):
    from app.setup import create_app
    from httpx import ASGITransport
    
    # Don't create app with env parameter since env is already loaded in prepare_db
    # This ensures we use the same database connection
    from fastapi import FastAPI
    from app.exception_handlers import exception_handlers
    from app.routers import root_router
    
    app = FastAPI(title="FastAPI")
    app.exception_handlers.update(exception_handlers)
    app.include_router(root_router)
    
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client
