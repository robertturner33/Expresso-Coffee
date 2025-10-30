from fastapi import FastAPI
from app.routers import root_router

app = FastAPI(title="FastAPI Starter")
app.include_router(root_router)
