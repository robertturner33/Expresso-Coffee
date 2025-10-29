from __future__ import annotations
from sqlalchemy import Integer, String, Boolean, Float, Text, Computed
from sqlalchemy.orm import Mapped, mapped_column
from app.db import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    type: Mapped[str] = mapped_column(String(50), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    vendor_id: Mapped[int] = mapped_column(Integer, nullable=False)
    purchasing_cost: Mapped[float] = mapped_column(Float, nullable=False)
    mark_up_percentage: Mapped[float] = mapped_column(Float, nullable=False)
    allergen_list: Mapped[str | None] = mapped_column(Text, nullable=True)
    sale_price: Mapped[float] = mapped_column(Float,Computed("purchasing_cost * (1 + mark_up_percentage / 100)", persisted=True))

