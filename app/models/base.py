from sqlalchemy.orm import DeclarativeBase


class BaseORMModel(DeclarativeBase):
    pass


__all__ = ["BaseORMModel"]
