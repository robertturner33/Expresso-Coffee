from dotenv import load_dotenv
from pathlib import Path
from .setup import create_app

project_root = Path(__file__).parent.parent.as_posix()
env_file = Path(project_root, 'environments', '.env')
load_dotenv(env_file)

app =  create_app()



