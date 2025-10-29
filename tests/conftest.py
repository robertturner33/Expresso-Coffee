import pytest
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, AsyncEngine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
from typing import AsyncGenerator, Generator

# Import application components
from app.main import app
from app.db import Base, get_db

# --- 1. Configuration for Real PostgreSQL Test DB ---

# FIX: Changed user from "user" to "postgres" to match the likely valid credentials.
TEST_DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost:5432/expresso_test"

# Create a special engine for testing
test_engine: AsyncEngine = create_async_engine(TEST_DATABASE_URL, echo=False)

# ... (The rest of the file remains the same)
