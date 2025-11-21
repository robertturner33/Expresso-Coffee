import os
from pathlib import Path
from sqlalchemy import create_engine, text, inspect
from dotenv import load_dotenv


def main():
    """Check ingredients table structure."""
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
    
    print("=== Customers Table Structure ===")
    if 'customers' in inspector.get_table_names():
        for col in inspector.get_columns('customers'):
            print(f"  {col['name']}: {col['type']}")
        
        # Check for data
        with engine.connect() as conn:
            count = conn.execute(text("SELECT COUNT(*) FROM customers")).scalar()
            print(f"\nRows in customers: {count}")
    
    print("\n=== Ingredients Table Structure ===")
    if 'ingredients' in inspector.get_table_names():
        for col in inspector.get_columns('ingredients'):
            print(f"  {col['name']}: {col['type']}")
        
        # Check for data
        with engine.connect() as conn:
            count = conn.execute(text("SELECT COUNT(*) FROM ingredients")).scalar()
            print(f"\nRows in ingredients: {count}")
            
            # Check if it has the timestamp columns from the script
            cols = [c['name'] for c in inspector.get_columns('ingredients')]
            if 'created_at' in cols and 'updated_at' in cols:
                print("✓ Has timestamp columns (created_at, updated_at)")
            else:
                print("✗ Missing timestamp columns")


if __name__ == "__main__":
    main()
