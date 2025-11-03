# Run this from the project root to start local development against a local Postgres
# Copies .env.example to .env if .env doesn't exist, then runs alembic upgrade and starts uvicorn
if (-Not (Test-Path -Path .env)) {
    Copy-Item -Path .env.example -Destination .env -Force
    Write-Host "Created .env from .env.example. Edit .env if you need to change DATABASE_URL."
}

$envFile = Get-Content .env | ConvertFrom-StringData
$env:DATABASE_URL = $envFile["DATABASE_URL"]

Write-Host "Running alembic upgrade head against $($env:DATABASE_URL)"
alembic upgrade head

Write-Host "Starting uvicorn (app.main:app)"
uvicorn app.main:app --reload
