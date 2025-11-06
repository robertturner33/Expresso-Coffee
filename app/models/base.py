from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column


class BaseORMModel(DeclarativeBase):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(),
        server_default=func.now(),
        server_onupdate=func.current_timestamp(),
        nullable=False,
    )
    pass


__all__ = ["BaseORMModel"]
