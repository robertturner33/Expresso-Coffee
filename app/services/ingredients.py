from ..repositories.ingredients import IngredientRepository
from ..schemas.ingredients import IngredientCreate, IngredientReadSchema, IngredientItemCreateSchema, IngredientItemReadSchema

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

    @classmethod
    def normalize_items(cls, ingredients_list: list[IngredientItemCreateSchema], ingredients:list[IngredientReadSchema]) -> list[IngredientItemReadSchema]:
        _product_list: list[IngredientItemReadSchema] = []
        if len(ingredients_list := ingredients_list):
            for ingredient_item in ingredients_list:
                product = next(
                    i for i in ingredients if i.id == ingredient_item.id
                )
                _product_list.append(
                    IngredientItemReadSchema.model_validate(
                        {**product.__dict__, "quantity": ingredient_item.quantity}
                    )
                )
        return _product_list