from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Integer, func, TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime


class BaseORMModel(DeclarativeBase):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(), server_default=func.now(), nullable=False
    )
    updated_at = mapped_column(
        TIMESTAMP(), server_default=func.now(), onupdate=func.now(), nullable=False
    )

SecondaryORMTable: type = BaseORMModel.registry.generate_base(name='SecondaryORMTable')



__all__ = ["BaseORMModel"]
