import asyncio
import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.db import Base, get_db
from app.main import app
from app.domains.ingredients.service import IngredientService

# -------------------------------
# 1️⃣ Create a separate test database
# -------------------------------

TEST_DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost:5432/expresso_test"

engine_test = create_async_engine(TEST_DATABASE_URL, echo=True)
TestingSessionLocal = sessionmaker(bind=engine_test, class_=AsyncSession, expire_on_commit=False)

# -------------------------------
# 2️⃣ Override FastAPI dependency
# -------------------------------

async def override_get_db():
    async with TestingSessionLocal() as session:
        yield session

app.dependency_overrides[get_db] = override_get_db

# -------------------------------
# 3️⃣ Pytest fixture: Create all tables before tests, drop after
# -------------------------------

@pytest.fixture(scope="session", autouse=True)
def event_loop():
    # Required for async tests
    loop = asyncio.get_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session", autouse=True)
async def create_test_database():
    # Create tables
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Drop tables after tests
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

# -------------------------------
# 4️⃣ Fixture: Async DB session
# -------------------------------

@pytest.fixture()
async def db_session():
    async with TestingSessionLocal() as session:
        yield session

# -------------------------------
# 5️⃣ Fixture: IngredientService
# -------------------------------

@pytest.fixture()
async def ingredient_service(db_session):
    return IngredientService(db_session)

# -------------------------------
# 6️⃣ Fixture: FastAPI test client
# -------------------------------

@pytest.fixture()
def client():
    with TestClient(app) as c:
        yield c