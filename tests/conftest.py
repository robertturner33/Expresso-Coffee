from pathlib import Path
from httpx import AsyncClient
import pytest
from dotenv import load_dotenv
from app.models import BaseORMModel   

project_root = Path(__file__).parent.parent.as_posix()
env_file = Path(project_root, 'environments', '.test.env')
load_dotenv(env_file)

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="session", autouse=True)
async def prepare_db():
    from app.db import database_connector
    """Drop/create all tables on the given async engine URL."""
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.create_all)
    yield
    async with database_connector.get_connection() as conn:
        await conn.run_sync(BaseORMModel.metadata.drop_all)

@pytest.fixture(scope="session", autouse=True)
async def async_client():
    from app.setup import create_app
    async with AsyncClient(app=create_app(), base_url="http://test") as client:
<<<<<<< HEAD
        yield client
=======
        yield client

>>>>>>> 94ca98b93bd87244499457b880d2b1a971b066de
