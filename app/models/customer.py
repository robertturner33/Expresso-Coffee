from sqlalchemy import Integer, String, Boolean, Numeric, DateTime, func
from app.models import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone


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
    phone_number: Mapped[String] = mapped_column(String(10), nullable=False)
    lifetime_spent: Mapped[Numeric] = mapped_column(
        Numeric(10, 2), default=0.00, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=True,
    )
