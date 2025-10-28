from typing import List as PyList, Dict as PyDict
from sqlalchemy import Integer, Float, String, DateTime, JSON
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from app.db import Base


class Purchase(Base):
    __tablename__ = "purchase"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True, unique=True)
    customer_id: Mapped[int|None] = mapped_column(Integer, nullable=True)
    promo_code_id: Mapped[int|None] = mapped_column(Integer, nullable=True)
    purchase_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    purchase_total: Mapped[float] = mapped_column(Float, nullable=False)
    products: Mapped[PyList[PyDict]] = mapped_column(JSON, nullable=False)
    payment_method: Mapped[str] = mapped_column(String(50), nullable=False)

    
    def __repr__(self):
        return f"<Purchase(id={self.id}, total={self.purchase_total})>"
