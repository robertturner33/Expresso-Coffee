import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv


def main():
    # Load environment variables from environments/.env
    project_root = Path(__file__).resolve().parents[1]
    env_path = project_root / "environments" / ".env"
    load_dotenv(env_path.as_posix())

    # Build admin URL to the target database using psycopg2
    db_name = os.environ["DB_NAME"]
    db_user = os.environ["DB_USER"]
    db_password = os.environ["DB_PASSWORD"]
    db_server = os.environ.get("DB_SERVER", "localhost")
    db_port = os.environ.get("DB_PORT", "5432")
    url = f"postgresql+psycopg2://{db_user}:{db_password}@{db_server}:{db_port}/{db_name}"

    engine = create_engine(url, future=True)
    target_revision = "b9bfc4ade6e6"
    with engine.begin() as conn:
        # Ensure alembic_version table exists
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS alembic_version (
            version_num VARCHAR(32) NOT NULL
        )
        """))
        # Reset and set to known local base revision
        conn.execute(text("DELETE FROM alembic_version"))
        conn.execute(text("INSERT INTO alembic_version (version_num) VALUES (:rev)"), {"rev": target_revision})
    print(f"Stamped database to revision {target_revision}")


if __name__ == "__main__":
    main()
