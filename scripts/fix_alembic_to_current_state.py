import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv


def main():
    """Update alembic_version to match actual database state."""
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
    
    # Database only has: customers, ingredients tables
    # But the migration chain shows these should also exist for 4934a345823e:
    # - drinks (916a47b86d05)
    # - products (6951bbf01845) 
    # - promo_codes (70812602a334)
    
    # Since only customers exists, set to ff4f7710a70e (create_customer)
    # Then manually run remaining migrations
    target_revision = "ff4f7710a70e"
    
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM alembic_version"))
        conn.execute(text("INSERT INTO alembic_version (version_num) VALUES (:rev)"), {"rev": target_revision})
    
    print(f"✓ Updated alembic_version to: {target_revision} (create_customer)")
    print("\n⚠️  WARNING: Your database has 'ingredients' table but is missing several others!")
    print("   This suggests migrations were run out of order or tables were created manually.")
    print("\nYou can now run: alembic upgrade head")
    print("\nThis will attempt to create:")
    print("  - products table (6951bbf01845)")
    print("  - promo_codes table (70812602a334)")  
    print("  - Re-create ingredients if needed (4934a345823e)")
    print("  - purchases, gift_cards, vendors, etc.")
    print("\n⚠️  The 'ingredients' table may cause conflicts. Consider backing up your data first.")


if __name__ == "__main__":
    main()
