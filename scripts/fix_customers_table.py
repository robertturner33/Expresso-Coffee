"""
Fix the customers table to match the current model schema.
"""
import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv


def main():
    """Rename columns in customers table to match model."""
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
    
    with engine.begin() as conn:
        # Check if we need to rename columns
        result = conn.execute(text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name = 'customers' 
            AND column_name IN ('firstname', 'lastname', 'first_name', 'last_name')
            ORDER BY column_name
        """))
        existing_cols = [row[0] for row in result.fetchall()]
        
        print(f"Current columns: {existing_cols}")
        
        if 'firstname' in existing_cols and 'first_name' not in existing_cols:
            print("\nRenaming 'firstname' to 'first_name'...")
            conn.execute(text("ALTER TABLE customers RENAME COLUMN firstname TO first_name"))
            print("✓ Done")
        
        if 'lastname' in existing_cols and 'last_name' not in existing_cols:
            print("Renaming 'lastname' to 'last_name'...")
            conn.execute(text("ALTER TABLE customers RENAME COLUMN lastname TO last_name"))
            print("✓ Done")
        
        # Add missing columns from BaseORMModel if needed
        result = conn.execute(text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name = 'customers' 
            AND column_name IN ('created_at', 'updated_at', 'phone_number')
        """))
        existing = [row[0] for row in result.fetchall()]
        
        if 'created_at' not in existing:
            print("\nAdding 'created_at' column...")
            conn.execute(text("""
                ALTER TABLE customers 
                ADD COLUMN created_at TIMESTAMP DEFAULT now() NOT NULL
            """))
            print("✓ Done")
        
        if 'updated_at' not in existing:
            print("Adding 'updated_at' column...")
            conn.execute(text("""
                ALTER TABLE customers 
                ADD COLUMN updated_at TIMESTAMP DEFAULT now()
            """))
            print("✓ Done")
        
        if 'phone_number' not in existing:
            print("Adding 'phone_number' column...")
            conn.execute(text("""
                ALTER TABLE customers 
                ADD COLUMN phone_number VARCHAR(10)
            """))
            print("✓ Done")
    
    print("\n✅ Customers table structure updated successfully!")
    print("\nNew structure:")
    
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT column_name, data_type 
            FROM information_schema.columns 
            WHERE table_name = 'customers' 
            ORDER BY ordinal_position
        """))
        for row in result:
            print(f"  {row[0]}: {row[1]}")


if __name__ == "__main__":
    main()
