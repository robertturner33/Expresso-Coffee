import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv


def main():
    """Reset alembic_version to start fresh migrations."""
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
        # Clear the alembic_version table
        conn.execute(text("DELETE FROM alembic_version"))
        print("Cleared alembic_version table")
    
    print("Database reset. You can now run: alembic upgrade head")


if __name__ == "__main__":
    main()
