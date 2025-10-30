from fastapi import APIRouter
from .ingredients import router as ingredients_router

root_router = APIRouter()
root_router.include_router(ingredients_router)