from pathlib import Path
import os
from dotenv import load_dotenv

project_root_dir = Path(__file__).parent.parent.as_posix()
env_file = Path(project_root_dir, "environments", ".env")

load_dotenv(env_file)

from app.setup import create_app
app = create_app()
