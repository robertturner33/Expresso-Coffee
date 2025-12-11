from datetime import datetime
from typing import Annotated
from pydantic import BaseModel, Field, PlainSerializer, model_validator
from ..utils.date_time import format_date_as_string
from ..exceptions import UnprocessableEntityError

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

    def model_dump(self, *args, **kwargs) -> dict:
        """Override model_dump to exclude unset fields by default."""
        kwargs = {**{"exclude_unset": True, "exclude_none": True}, **kwargs}
        return super().model_dump(*args, **kwargs)
    
    @model_validator(mode="before")
    def at_least_one_field_provided(cls, values: dict) -> dict:
        """Ensure at least one field is provided for update operations.

        Validates that the request contains at least one non-None field value
        before processing the update.

        Args:
            values: Dictionary of field values from the request.

        Returns:
            The validated dictionary of values.

        Raises:
            UnprocessableEntityError: If no fields are provided for update.
        """
        if not any(value is not None for value in values.values()):
            raise UnprocessableEntityError(
                "At least one field must be provided for update."
            )
        return values
    


class ModelGetSchema(BaseModel):
    model_config = {"extra": "forbid"}
