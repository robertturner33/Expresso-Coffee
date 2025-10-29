from http.client import HTTPException
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Purchase, Product


class PurchaseRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    
    def create(self, purchase: Purchase) -> Purchase:
        """
        Persist a Purchase SQLAlchemy object. This should be called inside a transaction block.
        """
        try:
            with self.session.begin():
                self.session.add(purchase)
                self.session.flush()
            self.session.refresh(purchase)
            return purchase
        except Exception:
            raise HTTPException(status_code=400, detail=str("Item couldn't be found."))

