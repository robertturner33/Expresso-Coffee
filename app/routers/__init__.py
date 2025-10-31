from fastapi import APIRouter
from .drinks import router as drinks_router

root_router = APIRouter()

root_router.include_router(drinks_router)