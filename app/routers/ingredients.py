from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.ingredients import IngredientCreate, IngredientRead
from app.service.ingredients import IngredientService
from app.db import database_connector 


async def get_db_session() -> AsyncSession:
    """Dependency for getting a database session."""
    async with database_connector.get_session() as session:
        yield session

async def get_ingredient_service(db: AsyncSession = Depends(get_db_session)) -> IngredientService:
    return IngredientService(db)

router = APIRouter(prefix="/ingredients", tags=["ingredients"])

@router.post("/", response_model=IngredientRead, status_code=status.HTTP_201_CREATED)
async def create_ingredient(
    ingredient: IngredientCreate,
    service: IngredientService = Depends(get_ingredient_service),
):
    """
    Create a new ingredient. Raises 400 if ingredient already exists.
    """
    try:
       
        return await service.create_ingredient(ingredient)
    except ValueError as e:
        
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))