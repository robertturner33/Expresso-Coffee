from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from pathlib import Path
import os


def main():
    project_root = Path(__file__).resolve().parents[1]
    load_dotenv((project_root / "environments" / ".env").as_posix())

    db_name = os.environ["DB_NAME"]
    db_user = os.environ["DB_USER"]
    db_password = os.environ["DB_PASSWORD"]
    db_server = os.environ.get("DB_SERVER", "localhost")
    db_port = os.environ.get("DB_PORT", "5432")
    url = f"postgresql+psycopg2://{db_user}:{db_password}@{db_server}:{db_port}/{db_name}"

    engine = create_engine(url, future=True)

    stmts = [
        "ALTER TABLE IF EXISTS ingredients ADD COLUMN IF NOT EXISTS created_at TIMESTAMPTZ NOT NULL DEFAULT now();",
        "ALTER TABLE IF EXISTS ingredients ADD COLUMN IF NOT EXISTS updated_at TIMESTAMPTZ NOT NULL DEFAULT now();",
    ]

    with engine.begin() as conn:
        for s in stmts:
            conn.execute(text(s))

    print("Ensured ingredients.created_at and ingredients.updated_at exist with defaults")


if __name__ == "__main__":
    main()
