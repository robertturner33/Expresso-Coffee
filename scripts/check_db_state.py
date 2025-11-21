import os
from pathlib import Path
from sqlalchemy import create_engine, text, inspect
from dotenv import load_dotenv


def main():
    """Check current database state to determine proper migration approach."""
    project_root = Path(__file__).resolve().parents[1]
    env_path = project_root / "environments" / ".env"
    load_dotenv(env_path.as_posix())

    db_name = os.environ["DB_NAME"]
    db_user = os.environ["DB_USER"]
    db_password = os.environ["DB_PASSWORD"]
    db_server = os.environ.get("DB_SERVER", "localhost")
    db_port = os.environ.get("DB_PORT", "5432")
    url = f"postgresql+psycopg2://{db_user}:{db_password}@{db_server}:{db_port}/{db_name}"

    engine = create_engine(url, future=True)
    inspector = inspect(engine)
    
    print("=== Current Database State ===\n")
    
    # Check alembic_version
    with engine.connect() as conn:
        try:
            result = conn.execute(text("SELECT version_num FROM alembic_version"))
            version = result.scalar()
            print(f"Current alembic_version: {version}")
        except Exception as e:
            print(f"Error reading alembic_version: {e}")
    
    print("\n=== Existing Tables ===")
    tables = inspector.get_table_names()
    for table in sorted(tables):
        print(f"  - {table}")
    
    print(f"\nTotal tables: {len(tables)}")
    
    # Check if drink_ingredients table exists (from the new migration)
    if 'drink_ingredients' in tables:
        print("\n✓ drink_ingredients table exists (migration ab12cd34ef56 was applied)")
    else:
        print("\n✗ drink_ingredients table does NOT exist (migration ab12cd34ef56 not applied)")
    
    # Check drinks table for ingredients column
    if 'drinks' in tables:
        columns = [col['name'] for col in inspector.get_columns('drinks')]
        if 'ingredients' in columns:
            print("✗ drinks.ingredients column still exists (should be removed by ab12cd34ef56)")
        else:
            print("✓ drinks.ingredients column removed (migration ab12cd34ef56 was applied)")
        print(f"   Drinks columns: {', '.join(columns)}")


if __name__ == "__main__":
    main()
