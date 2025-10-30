from fastapi import FastAPI
from app.routers import root_router


app = FastAPI(title="FastAPI")
app.include_router(root_router)

