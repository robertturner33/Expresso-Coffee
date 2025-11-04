from sqlalchemy import Column, Integer, String, Date, Float,Boolean
from .base import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column


class Gift_Card(BaseORMModel):
    __tablename__ = "giftcards"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    code: Mapped[str] = mapped_column(String, nullable=False)
    purchase_date: Mapped[Date] = mapped_column(Date, nullable=False)
    initial_balance:Mapped[float] = mapped_column(Float, nullable=False)
    remaining_balance:Mapped[float] = mapped_column(Float, nullable=False)
    active:Mapped[bool] = mapped_column (Boolean, nullable=False, default=True)
    



