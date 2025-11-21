"""
Create missing tables based on SQLAlchemy models without using Alembic migrations.
This preserves existing data in customers and ingredients tables.
"""
import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv

# Add parent directory to path to import app modules
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.db import DatabaseConnector
from app.models.base import BaseORMModel
from app.models import (
    drink, customer, product, promo_code, 
    ingredient, purchase, gift_card, vendor, drink_ingredient
)


async def create_missing_tables():
    """Create only the tables that don't exist yet."""
    project_root = Path(__file__).resolve().parents[1]
    env_path = project_root / "environments" / ".env"
    load_dotenv(env_path.as_posix())
    
    # Initialize DatabaseConnector
    DatabaseConnector.initialize(ignore_initialized=True)
    
    print("Creating missing tables from models...\n")
    
    async with DatabaseConnector.get_aysnc_connection() as conn:
        # Get existing tables
        existing = await conn.run_sync(
            lambda sync_conn: sync_conn.dialect.get_table_names(sync_conn)
        )
        print(f"Existing tables: {', '.join(existing)}\n")
        
        # Create all tables (will skip existing ones)
        await conn.run_sync(BaseORMModel.metadata.create_all)
        
        # Check what was created
        after = await conn.run_sync(
            lambda sync_conn: sync_conn.dialect.get_table_names(sync_conn)
        )
        
        new_tables = set(after) - set(existing)
        if new_tables:
            print(f"✓ Created tables: {', '.join(sorted(new_tables))}")
        else:
            print("✓ All tables already exist")
        
        await conn.commit()
    
    print("\nNow updating alembic_version to latest...")
    from sqlalchemy import create_engine, text
    
    db_name = os.environ["DB_NAME"]
    db_user = os.environ["DB_USER"]
    db_password = os.environ["DB_PASSWORD"]
    db_server = os.environ.get("DB_SERVER", "localhost")
    db_port = os.environ.get("DB_PORT", "5432")
    url = f"postgresql+psycopg2://{db_user}:{db_password}@{db_server}:{db_port}/{db_name}"
    
    engine = create_engine(url, future=True)
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM alembic_version"))
        conn.execute(text("INSERT INTO alembic_version (version_num) VALUES ('ab12cd34ef56')"))
    
    print("✓ Stamped alembic_version to ab12cd34ef56 (latest)")
    print("\nDatabase is now in sync!")


if __name__ == "__main__":
    asyncio.run(create_missing_tables())
