from ..repositories.promo_codes import promo_code_repository
from ..schemas.promo_code import PromoCreate, PromoCodeRead, PromoCodeGetSchema
from ..exceptions import NotFoundError, BadRequestError
from ..enums import PromoCodeType


class PromoCodeService:
    async def create_promo(self, create_data: PromoCreate) -> PromoCodeRead:
        """Create a new promo code and return its read-schema representation.

        Args:
            create_data (PromoCreate): validated input payload for promo
                creation.

        Returns:
            PromoCodeRead: the created promo as a Pydantic model (includes
            fields such as `id`, `created_at`, and `updated_at`).

        Raises:
            ValueError: If business rules are violated.
            Propagates any exceptions from the repository layer (e.g.
            IntegrityError) to allow higher layers to convert them into
            HTTP responses.
        """
        existing_promo_name = await promo_code_repository.get(create_data.name)
        if existing_promo_name is not None:
            raise BadRequestError(
                f"Promo code with name '{create_data.name}' already exists."
            )
        if create_data.end_date <= create_data.start_date:
            raise BadRequestError("end_date must be after start_date")

        if create_data.type == PromoCodeType.PERCENT:
            if not float(create_data.amount).is_integer():
                raise BadRequestError(
                    "Amount must be a whole number when type is 'percent'."
                )
        elif create_data.type == PromoCodeType.FLAT:
            if round(create_data.amount, 2) != create_data.amount:
                raise BadRequestError(
                    "Amount only supports two decimal precision when type is 'flat'."
                )

        promo_code = await promo_code_repository.create(**create_data.model_dump())
        return PromoCodeRead.model_validate(promo_code)

    async def get(self, id_or_name: int | str) -> PromoCodeRead:
        """Retrieve a promo code by its ID or name.

        Args:
            id_or_name: The ID or name of the promo code to retrieve.

        Returns:
            PromoCodeRead: The retrieved promo code as a Pydantic model.

        Raises:
            NotFoundError: If promo code not found.
        """

        promo_code = await promo_code_repository.get(id_or_name)
        if promo_code is None:
            raise NotFoundError(
                f"Promo code with {'id' if isinstance(id_or_name, int) else 'name'} '{id_or_name}'"
            )
        return PromoCodeRead.model_validate(promo_code)


promo_code_service = PromoCodeService()
