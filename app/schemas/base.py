from datetime import datetime
from typing import Annotated, Any
from pydantic import BaseModel, BeforeValidator, Field, PlainSerializer, model_validator

from ..exceptions import UnprocessableEntityError

from ..validators import number_validator
from ..utils.date_time import format_date_as_string


class ModelCreateSchema(BaseModel):
    """Base class for Create schemas"""

    model_config = {"extra": "forbid"}


class ModelReadSchema(BaseModel):
    model_config = {"from_attributes": True}


class ModelReadSchemaWithDates(ModelReadSchema):
    created_at: Annotated[datetime, PlainSerializer(format_date_as_string)] = Field()
    updated_at: Annotated[datetime, PlainSerializer(format_date_as_string)] = Field()


class ModelReadSchemaWithID(ModelReadSchema):
    id: int = Field()


class ModelReadSchemaWithIDDates(
    ModelReadSchemaWithID,
    ModelReadSchemaWithDates,
): ...


class ModelUpdateSchema(BaseModel):
    """Base class for Create schemas"""

    model_config = {"extra": "forbid"}

    def model_dump(self, *args, **kwargs) -> dict[str, Any]:
        """Override model_dump to exclude unset fields by default."""
        kwargs = {**{"exclude_unset": True, "exclude_none": True}, **kwargs}
        return super().model_dump(*args, **kwargs)


class ModelPatchSchema(BaseModel):
    """Base class for Create schemas"""

    model_config = {"extra": "forbid"}

    @model_validator(mode="before")
    def at_least_one_field_provided(cls, values: dict) -> dict:
        if not any(value is not None for value in values.values()):
            raise UnprocessableEntityError(
                "At least one field must be provided for a patch operation."
            )
        return values


class ModelGetSchema(BaseModel):
    model_config = {"extra": "forbid"}


class ItemQuantitySchema(BaseModel):
    model_config = {"extra": "ignore", "from_attributes": True}
    id: Annotated[
        int, BeforeValidator(lambda x: number_validator(x, allow_negative=False))
    ]
    quantity: Annotated[
        int, BeforeValidator(lambda x: number_validator(x, allow_negative=False))
    ]
