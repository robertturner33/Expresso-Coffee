from http.client import HTTPException
from sqlalchemy import insert
from sqlalchemy.orm import Session
from app.purchase.model import Purchase


class PurchaseRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    
    def create_purchase(self, purchase: Purchase) -> Purchase:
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
            raise HTTPException(status_code=400, detail=str("Purchase could not be created due to invalid data."))
        
    
        