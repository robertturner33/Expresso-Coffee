from __future__ import annotations
from typing import TYPE_CHECKING
from sqlalchemy import JSON, Integer, Boolean, CheckConstraint, Float, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import BaseORMModel
from ..enums import ProductTypeEnum

if TYPE_CHECKING:
    from .vendor import Vendor

class Product(BaseORMModel):
    __tablename__ = "products"
    name: Mapped[str] = mapped_column(String(), nullable=False, unique=True)
    type: Mapped[ProductTypeEnum] = mapped_column(String(), nullable=False) 
    active: Mapped[bool] = mapped_column(Boolean(True), nullable=False, default=True)
    purchasing_cost: Mapped[float] = mapped_column(Float(), nullable=False)
    allergen_list: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    markup_percentage: Mapped[float] = mapped_column(Float(), nullable=False, default=0.00)
    vendor_id: Mapped[int] = mapped_column(Integer(), nullable=False)
    #vendor_id: Mapped[int] = mapped_column(ForeignKey("vendors.id", name='product_vendor'), nullable=False)
    #vendor: Mapped["Vendor"] = relationship(lazy="selectin", foreign_keys=[vendor_id])

    __table_args__ = (
        CheckConstraint(
            type.in_([e.value for e in ProductTypeEnum]),
            name="check_product_type_valid",
        ),
    )

__all__ = ["Product"]