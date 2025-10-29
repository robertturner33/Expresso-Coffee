from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import AsyncGenerator

# FIX: Change user to 'postgres' to match the system's likely valid user
DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost:5432/expresso" 

# Base class for models
Base = declarative_base()
# ... (rest of the file remains the same)

# Async engine
engine = create_async_engine(
    DATABASE_URL,
    echo=True, # Set to False in production for performance
)

# Async session factory
AsyncSessionLocal = sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession
)

# ----------------------------------------------------
# FastAPI Dependency Function
# ----------------------------------------------------
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency function that provides a database session for FastAPI routes.
    The session is closed automatically after the route handler is executed.
    """
    db = AsyncSessionLocal()
    try:
        # NOTE: We do not call begin() or commit() here. 
        # The repository/service layer should handle commit/rollback.
        yield db
    finally:
        # Essential: Ensures the session is closed and connections are returned to the pool.
        await db.close()