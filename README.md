FastAPI Starter
================

This minimal starter contains a small FastAPI app with SQLAlchemy models and Alembic migration config. It's intended for teaching newcomers how to work on a team and implement small user stories. Developers should run a local Postgres instance (not provided here) and point the app at it.

Files provided to help local development:
- `.env.example` — copy to `.env` and edit `DATABASE_URL` if needed. The default points to localhost:5432.
- `scripts/run_dev.ps1` — PowerShell helper that creates `.env` from `.env.example` (if needed), runs `alembic upgrade head`, and starts the app with Uvicorn.

Quickstart
----------

1. Install Scoop

Run the following lines one at a time in Powershell:


```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
winget install --id=Python.Python.3.11 -e
```

2. Use Scoop to install pipx

Open a new git bash window and run:
```bash
scoop install pipx
```

and then:
```bash
pipx ensurepath
```

Once pipx is installed, close any bash windows and open a new one before trying to use it to install poetry.


3. Install Poetry using pipx

```bash
pipx install poetry
```
4. Use Poetry to install the virtual environment for this project:

For this one, make sure you open a bash to the project directory before you run the following:

```bash
poetry env use 3.11
poetry install
poetry shell
```

5. Run a local Postgres instance on port 5432 (not provided in this repo). Example connection string used by the app:

```
postgresql+asyncpg://postgres:postgres@localhost:5432/expresso
```

Copy `.env.example` to `.env` and edit if you need to change `DATABASE_URL`. Then run the PowerShell helper to migrate and start the app:

```powershell
.\scripts\run_dev.ps1
```

3. Set DATABASE_URL if you want a non-default DB. Default used by the app:

```
postgresql+asyncpg://postgres:postgres@localhost:5432/postgres
```

4. Create and run Alembic migrations:

```powershell
alembic upgrade head
```

5. Run the app with Uvicorn:

```powershell
uvicorn app.main:app --reload
```

Endpoints
---------

- POST /customers/ - create a customer
