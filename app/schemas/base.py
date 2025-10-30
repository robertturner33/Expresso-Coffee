from pydantic import BaseModel, Field


class ModelBaseSchema(BaseModel):
    """Base class for Schemas with config."""
    model_config = {"extra": "forbid"}


class ModelCreateSchema(ModelBaseSchema):
    """Base class for Create schemas"""
    pass


class ModelReadSchema(ModelBaseSchema):
    """Base class for Read schemas"""
    model_config = {"from_attributes": True, "extra": "ignore"}


class ModelReadSchemaWithID(ModelReadSchema):
    """Base class for Read schemas with ID"""
    id: int = Field(ge=1)


class ModelUpdateSchema(ModelBaseSchema):
    """Base class for Update schemas"""
    pass