import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

def main():
    """Check what ingredients exist in the database."""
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
    
    with engine.connect() as conn:
        result = conn.execute(text("SELECT id, name, active FROM ingredients ORDER BY id"))
        ingredients = result.fetchall()
        
        print("=== Ingredients in Database ===\n")
        if ingredients:
            for ing in ingredients:
                status = "✓" if ing[2] else "✗"
                print(f"  {status} ID {ing[0]}: {ing[1]} (active={ing[2]})")
        else:
            print("  No ingredients found!")
        
        print(f"\nTotal ingredients: {len(ingredients)}")


if __name__ == "__main__":
    main()
