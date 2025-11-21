import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv


def main():
    """Safely stamp database, skipping migrations for existing tables."""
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
    
    print("⚠️  IMPORTANT DECISION REQUIRED ⚠️\n")
    print("Your database has:")
    print("  ✓ customers table (with different schema than migrations)")
    print("  ✓ ingredients table (4 rows of data)")
    print("  ✗ Missing: drinks, products, promo_codes, purchases, gift_cards, vendors\n")
    
    print("OPTIONS:\n")
    print("1. STAMP to ab12cd34ef56 (latest) - Skip all existing table creations")
    print("   This assumes all tables will be created manually or already exist")
    print("   Only future migrations will run\n")
    
    print("2. STAMP to 916a47b86d05 (drinks) - Start from first migration")
    print("   Alembic will try to create ALL tables including customers/ingredients")
    print("   Will fail if tables exist\n")
    
    print("3. MANUAL - Let me help you create missing tables one by one")
    print("   Safest for preserving your data\n")
    
    choice = input("Enter choice (1, 2, or 3): ").strip()
    
    if choice == "1":
        target = "ab12cd34ef56"
        with engine.begin() as conn:
            conn.execute(text("DELETE FROM alembic_version"))
            conn.execute(text("INSERT INTO alembic_version (version_num) VALUES (:rev)"), {"rev": target})
        print(f"\n✓ Stamped database to {target}")
        print("⚠️  You'll need to manually create missing tables or they won't exist!")
        
    elif choice == "2":
        target = "916a47b86d05"
        with engine.begin() as conn:
            conn.execute(text("DELETE FROM alembic_version"))
            conn.execute(text("INSERT INTO alembic_version (version_num) VALUES (:rev)"), {"rev": target})
        print(f"\n✓ Stamped database to {target}")
        print("Now run: alembic upgrade head")
        print("⚠️  This will likely fail when trying to create customers/ingredients!")
        
    elif choice == "3":
        print("\nLet's create the missing tables manually...")
        print("I'll need to create a script to add the missing tables without touching existing ones.")
        
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
