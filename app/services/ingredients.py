from ..repositories.ingredients import IngredientRepository
from ..schemas.ingredients import IngredientCreate, IngredientReadSchema

class IngredientService:
    _instance: 'IngredientService | None' = None
    def __new__(cls) -> "IngredientService":
        if instance := cls._instance:
            return instance
        cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    async def create(cls, ingredient_data: IngredientCreate) -> IngredientReadSchema:
        """Create ingredient handling domain/business concerns (validation already done by schema)."""
        ingredient  = await IngredientRepository.create(**ingredient_data.model_dump())
        return IngredientReadSchema.model_validate(ingredient)

   