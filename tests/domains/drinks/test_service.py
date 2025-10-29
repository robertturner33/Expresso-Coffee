import pytest
from unittest.mock import AsyncMock, MagicMock
from app.domains.drinks.service import DrinkService
from app.domains.drinks.schemas import DrinkCreate
from app.domains.drinks.models import Drink
from sqlalchemy.ext.asyncio import AsyncSession
from typing import cast


# --- Fixtures ---

@pytest.fixture
def mock_repo():
    """Fixture to create a mock DrinkRepository."""
    repo = MagicMock()
    # Ensure repository methods are mocked as async functions
    repo.get_by_name = AsyncMock()
    repo.create = AsyncMock()
    return repo

@pytest.fixture
def drink_create_data():
    """Fixture for valid DrinkCreate data based on the new model structure."""
    return DrinkCreate(
        name="Hot Chocolate",
        active=True,
        price=3.50,
        size="medium",
        ingredients="cocoa powder, steamed milk, sugar"
    )

# --- Service Tests ---

@pytest.mark.asyncio
async def test_create_new_drink_success(mock_repo, drink_create_data):
    """
    Test case: Successfully create a new drink when no duplicate exists.
    """
    # Arrange
    service = DrinkService(cast(AsyncSession, MagicMock()))
    service.repo = mock_repo 

    # 1. Simulate no existing drink returned by the repository
    mock_repo.get_by_name.return_value = None
    
    # 2. Simulate the successful creation result
    created_drink = Drink(id=5, **drink_create_data.model_dump())
    mock_repo.create.return_value = created_drink

    # Act
    result = await service.create_drink(drink_create_data)

    # Assert
    assert result.id == 5
    assert result.name == drink_create_data.name
    # Verify repository methods were called correctly
    mock_repo.get_by_name.assert_called_once_with(drink_create_data.name)
    mock_repo.create.assert_called_once_with(drink_create_data)


@pytest.mark.asyncio
async def test_create_drink_already_exists(mock_repo, drink_create_data):
    """
    Test case: Attempt to create a drink that already exists (by name).
    Should raise a ValueError and prevent persistence.
    """
    # Arrange
    service = DrinkService(cast(AsyncSession, MagicMock()))
    service.repo = mock_repo 

    # 1. Simulate an existing drink being returned
    existing_drink = Drink(id=5, **drink_create_data.model_dump())
    mock_repo.get_by_name.return_value = existing_drink
    
    # Act / Assert
    with pytest.raises(ValueError) as excinfo:
        await service.create_drink(drink_create_data)

    # Assert the correct error message is raised
    assert f"Drink '{drink_create_data.name}' already exists." in str(excinfo.value)
    # Verify the creation method was NOT called
    mock_repo.create.assert_not_called()
