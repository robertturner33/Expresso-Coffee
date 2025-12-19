from sqlalchemy import String, Date, Float,Boolean
from .base import BaseORMModel
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date 


class GiftCard(BaseORMModel):
    __tablename__ = "giftcards"

    code: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    purchase_date: Mapped[date] = mapped_column(Date, nullable=False, default=date.today())
    initial_balance: Mapped[float] = mapped_column(Float, nullable=False)
    remaining_balance: Mapped[float] = mapped_column(Float, nullable=False)
    active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


__all__ = ['GiftCard']
