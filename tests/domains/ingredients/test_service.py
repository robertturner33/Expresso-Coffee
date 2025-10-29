import pytest
from unittest.mock import AsyncMock, MagicMock
from app.domains.ingredients.service import IngredientService
from app.domains.ingredients.schemas import IngredientCreate
from app.domains.ingredients.models import Ingredient
from sqlalchemy.ext.asyncio import AsyncSession
from typing import cast


# Setup fixtures for testing
@pytest.fixture
def mock_repo():
    """Fixture to create a mock IngredientRepository."""
    # We use MagicMock and cast to satisfy type hints, but the methods are AsyncMock
    repo = MagicMock()
    repo.get_by_name = AsyncMock()
    repo.create = AsyncMock()
    return repo

@pytest.fixture
def ingredient_create_data():
    """Fixture for valid IngredientCreate data."""
    return IngredientCreate(
        name="Test Coffee Bean",
        active=True,
        purchasing_cost=15.50,
        unit_amount=1000.0,
        unit_of_measure="grams",
        allergens=None,
    )

@pytest.fixture
def db_session_mock():
    """Mock for an AsyncSession (not strictly needed for service tests, but good practice)."""
    return cast(AsyncSession, MagicMock(spec=AsyncSession))


# --- Service Tests ---
@pytest.mark.asyncio
async def test_create_new_ingredient_success(mock_repo, ingredient_create_data, db_session_mock):
    """
    Test case: Successfully create a new ingredient.
    AC: When I make a request, a new ingredient is created and persisted.
    """
    # Arrange
    service = IngredientService(db_session_mock)
    service.repo = mock_repo # Inject mock repository

    # Simulate no existing ingredient
    mock_repo.get_by_name.return_value = None
    
    # Simulate the creation result (a mock Ingredient model)
    created_ingredient = Ingredient(id=1, **ingredient_create_data.dict())
    mock_repo.create.return_value = created_ingredient

    # Act
    result = await service.create_ingredient(ingredient_create_data)

    # Assert
    assert result.id == 1
    assert result.name == ingredient_create_data.name
    # Verify repository methods were called correctly
    mock_repo.get_by_name.assert_called_once_with(ingredient_create_data.name)
    mock_repo.create.assert_called_once_with(ingredient_create_data)


@pytest.mark.asyncio
async def test_create_ingredient_already_exists(mock_repo, ingredient_create_data, db_session_mock):
    """
    Test case: Attempt to create an ingredient that already exists (by name).
    The service layer should raise a ValueError.
    """
    # Arrange
    service = IngredientService(db_session_mock)
    service.repo = mock_repo # Inject mock repository

    # Simulate an existing ingredient being returned
    existing_ingredient = Ingredient(id=1, **ingredient_create_data.dict())
    mock_repo.get_by_name.return_value = existing_ingredient
    
    # Act / Assert
    with pytest.raises(ValueError) as excinfo:
        await service.create_ingredient(ingredient_create_data)

    # Assert the correct error message is raised
    assert f"Ingredient '{ingredient_create_data.name}' already exists." in str(excinfo.value)
    # Verify create was NOT called
    mock_repo.create.assert_not_called()