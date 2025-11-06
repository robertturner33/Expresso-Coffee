from sqlalchemy import Integer, String, Boolean, Numeric, DateTime, func
from app.models import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.ext.declarative import declarative_base


class Customer(BaseORMModel):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, unique=True
    )
    active: Mapped[Boolean] = mapped_column(Boolean, default=True, nullable=False)
    first_name: Mapped[String] = mapped_column(String(50), nullable=False)
    last_name: Mapped[String] = mapped_column(String(50), nullable=False)
    email: Mapped[String] = mapped_column(
        String, index=True, nullable=False, unique=True
    )
    lifetime_spent: Mapped[Numeric] = mapped_column(
        Numeric(10, 2), default=0.00, nullable=False
    )
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), onupdate=func.now()
    )
