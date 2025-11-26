from datetime import datetime
from typing import Annotated
from pydantic import BaseModel, Field, PlainSerializer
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
    
class ModelReadSchemaWithIDDates( ModelReadSchemaWithID, ModelReadSchemaWithDates,):
    ...
    
class ModelUpdateSchema(BaseModel):
    """Base class for Create schemas"""

    model_config = {"extra": "forbid"}


class ModelGetSchema(BaseModel):
    model_config = {"extra": "forbid"}