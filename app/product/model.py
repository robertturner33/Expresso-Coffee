from typing import List
from sqlalchemy import Boolean, ForeignKey, Integer, Float, Numeric, String, Text
from sqlalchemy.orm import  Mapped, mapped_column

from app.db import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    type: Mapped[str] = mapped_column(String(64), nullable=False)
    name: Mapped[str] = mapped_column(String(64), nullable=False)
    active: Mapped[bool]= mapped_column(Boolean, default=True, nullable=False)
    vendor_id: Mapped[int]= mapped_column(Integer, ForeignKey("vendors.id", ondelete="CASCADE"), nullable=False)
    purchase_cost: Mapped[float]= mapped_column(Numeric(10,2), nullable=False)
    markup_percentage: Mapped[float]= mapped_column(Numeric(5,2), nullable=False)
    allergen_list: Mapped[str|None]= mapped_column(Text, nullable=True)
