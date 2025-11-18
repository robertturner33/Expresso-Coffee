from datetime import datetime
from pydantic import BaseModel, Field


class ModelCreateSchema(BaseModel):
    """Base class for Create schemas"""

    model_config = {"extra": "forbid"}


class ModelReadSchema(BaseModel):
    model_config = {"from_attributes": True, "extra": "ignore"}

class ModelReadSchemaWithDates(ModelReadSchema):
    created_at: datetime = Field()
    updated_at: datetime = Field()

class ModelReadSchemaWithID(ModelReadSchema):
    id: int = Field()
    
class ModelReadSchemaWithIDDates( ModelReadSchemaWithID, ModelReadSchemaWithDates,):
    ...
    
class ModelUpdateSchema(BaseModel):
    """Base class for Create schemas"""

    model_config = {"extra": "forbid"}


