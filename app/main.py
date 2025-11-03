from pathlib import Path
import os
from dotenv import load_dotenv

project_root_dir = Path(__file__).parent.parent.as_posix()
<<<<<<< HEAD
env_file = Path(project_root_dir, "environments", ".env")
load_dotenv(env_file)
from app.setup import create_app

=======
env_file = Path(project_root_dir, "environment", ".env")

load_dotenv(env_file)

from app.setup import create_app
>>>>>>> c73dea272dc65a7b4fe08fc19875161c02885f4c
app = create_app()
