from __future__ import annotations
from sqlalchemy import JSON, Integer, String, Boolean, Float, Text, Computed
from sqlalchemy.orm import Mapped, mapped_column
from .base import BaseORMModel


class Product(BaseORMModel):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    type: Mapped[str] = mapped_column(String(50), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    vendor_id: Mapped[int] = mapped_column(Integer, nullable=False)
    purchasing_cost: Mapped[float] = mapped_column(Float, nullable=False)
    mark_up_percentage: Mapped[float] = mapped_column(Float, nullable=False)
    allergen_list: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    
