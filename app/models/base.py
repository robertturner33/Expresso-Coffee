from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Integer, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime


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
