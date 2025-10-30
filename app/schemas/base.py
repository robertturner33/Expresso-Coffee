from pydantic import BaseModel, Field


class ModelCreateSchema(BaseModel):
    """Base schema for creating models."""

    model_config = {"extra": "forbid"}


class ModelReadSchema(BaseModel):
    model_config = {"from_attributes": True, "extra": "ignore"}


class ModelReadSchemaWithID(ModelReadSchema):
    """Base class for Read schemas"""

    id: int = Field()


class ModelUpdateSchema(BaseModel):
    """Base class for Create schemas"""

    model_config = {"extra": "forbid"}
