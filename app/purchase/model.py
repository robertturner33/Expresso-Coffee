from sqlalchemy import Column, Integer, Float, String, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from purchase.schema import PurchaseProductItem
from app.db import Base


class Purchase(Base):
    __tablename__ = "purchase"

    id: Mapped[int] = Column(Integer, primary_key=True, index=True, autoincrement=True, unique=True)
    customer_id: Mapped[int] = Column(Integer, ForeignKey("customer.id"), nullable=False)
    promo_code_id: Mapped[int] = Column(Integer, ForeignKey("promo_code.id"), nullable=True)
    purchase_date: Mapped[datetime] = Column(DateTime, default=datetime.utcnow)
    purchase_total: Mapped[float] = Column(Float, nullable=False)
    products: Mapped[List[PurchaseProductItem]] = Column(JSON, nullable=False)
    payment_method: Mapped[str] = Column(String(50), nullable=False)

    
    customer = relationship("Customer", back_populates="purchases", lazy="joined")
    promo_code = relationship("PromoCode", back_populates="purchases", lazy="joined")

    def __repr__(self):
        return f"<Purchase(id={self.id}, customer_id={self.customer_id}, total={self.purchase_total})>"
