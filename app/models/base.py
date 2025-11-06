from sqlalchemy.orm import DeclarativeBase, declared_attr
from sqlalchemy import Column, DateTime
from datetime import datetime

class TimestampMixin:
    """Mixin for created and updated timestamps for auditing purposes."""

    @declared_attr
    def created_at(cls):
        
        return Column(DateTime, default=datetime.utcnow, nullable=False)

    @declared_attr
    def updated_at(cls):
        
        return Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class BaseORMModel(DeclarativeBase):
    pass


__all__ = ["BaseORMModel"]
