from ..repositories.promo_codes import promo_code_repository
from ..schemas.promo_code import PromoCreate, PromoCodeRead, PromoCodeGetSchema
from ..exceptions import NotFoundError, UnprocessableEntityError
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
        # Validate business rules: dates and amount based on type
        if create_data.end_date <= create_data.start_date:
            raise ValueError("end_date must be after start_date")

        if create_data.type == PromoCodeType.PERCENT:
            if not float(create_data.amount).is_integer():
                raise ValueError(
                    "Amount must be a whole number when type is 'percent'."
                )
        elif create_data.type == PromoCodeType.FLAT:
            if round(create_data.amount, 2) != create_data.amount:
                raise ValueError(
                    "Amount only supports two decimal precision when type is 'flat'."
                )

        promo_code = await promo_code_repository.create(**create_data.model_dump())
        return PromoCodeRead.model_validate(promo_code)

    async def get(self, id_or_name: str | int | None) -> PromoCodeRead:
        """Retrieve a promo code by its name or ID.

        Args:
            id_or_name: The ID or name of the promo code to retrieve.

        Returns:
            PromoCodeRead: The retrieved promo code as a Pydantic model.

        Raises:
            UnprocessableEntityError: If id_or_name is None.
            NotFoundError: If promo code not found.
        """
        if id_or_name is None:
            raise UnprocessableEntityError("Either 'id' or 'name' must be provided")

        promo_code = await promo_code_repository.get(id_or_name)
        if promo_code is None:
            raise NotFoundError(
                f"Promo code with {'id' if isinstance(id_or_name, int) else 'name'} '{id_or_name}'"
            )
        return PromoCodeRead.model_validate(promo_code)

    async def get_with_params(self, params: PromoCodeGetSchema) -> PromoCodeRead:
        """Retrieve a promo code using PromoCodeGetSchema with validation.

        Args:
            params (PromoCodeGetSchema): Schema containing either id or name.

        Returns:
            PromoCodeRead: The retrieved promo code as a Pydantic model.

        Raises:
            UnprocessableEntityError: If neither or both parameters provided,
                or if name is numeric-only.
            NotFoundError: If promo code not found.
        """
        if params.id is None and params.name is None:
            raise UnprocessableEntityError(
                "Either 'id' or 'name' must be provided as a query parameter"
            )

        if params.id is not None and params.name is not None:
            raise UnprocessableEntityError(
                "Only one of 'id' or 'name' can be provided as a query parameter"
            )

        if params.name is not None:
            if params.name.isdigit():
                raise UnprocessableEntityError(
                    "Name cannot be numeric-only. Use 'id' parameter for numeric lookups"
                )

        id_or_name: str | int = params.id if params.id is not None else params.name  # type: ignore
        return await self.get(id_or_name)


promo_code_service = PromoCodeService()
