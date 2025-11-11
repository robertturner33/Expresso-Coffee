from sqlalchemy.orm import DeclarativeBase, declared_attr
from sqlalchemy import TIMESTAMP, Column, DateTime, Integer, func
from sqlalchemy.orm import Mapped, mapped_column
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
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(),
        server_default=func.now(),
        server_onupdate=func.current_timestamp(),
        nullable=False,
    )
    pass


__all__ = ["BaseORMModel"]
