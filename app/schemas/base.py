from pydantic import BaseModel, Field


<<<<<<< HEAD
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
=======
class ModelCreateSchema(BaseModel):
    """Base class for Create schemas"""
    model_config = {"extra":"forbid"}


class ModelReadSchema(BaseModel):
    model_config = {"from_attributes":True, "extra":"ignore"}

class ModelReadSchemaWithID(ModelReadSchema):
    """Base class for Read schemas"""
    id: int = Field()

class ModelUpdateSchema(BaseModel):
    """Base class for Create schemas"""
    model_config = {"extra":"forbid"}
>>>>>>> d02366fd86b1371d139b205bc0326107af46145d
