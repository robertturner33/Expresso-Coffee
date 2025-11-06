from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..schemas.drinks import DrinkCreate, DrinkRead
from ..service.drinks import DrinkService
from ..db import database_connector 

router = APIRouter(prefix="/drinks", tags=["drinks"])

async def get_db_session() -> AsyncSession:
    """Dependency for getting a database session."""
    async with database_connector.get_session() as session:
        yield session

async def get_drink_service(db: AsyncSession = Depends(get_db_session)) -> DrinkService:
    return DrinkService(db)

router = APIRouter(prefix="/drinks", tags=["drinks"])

@router.post("/", response_model=DrinkRead, status_code=status.HTTP_201_CREATED)
async def create_drink(
    drink: DrinkCreate,
    service: DrinkService = Depends(get_drink_service),
):
    """
    Create a new drink. Raises 400 if drink already exists.
    """
    try:

        return await service.create_drink(drink)
    except ValueError as e:
        
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))