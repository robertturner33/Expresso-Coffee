from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from ..schemas.drinks import DrinkCreate, DrinkRead
from ..service.drinks import DrinkService
from ..db import get_db

router = APIRouter(prefix="/drinks", tags=["drinks"])

async def get_drink_service(db: AsyncSession = Depends(get_db)) -> DrinkService:
    return DrinkService(db)

@router.post("/", response_model=DrinkRead)
async def create_drink(drink: DrinkCreate, service: DrinkService = Depends(get_drink_service)):
    try:
        return await service.create_drink(drink)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[DrinkRead])
async def list_drinks(service: DrinkService = Depends(get_drink_service)):
    return await service.list_drinks()
