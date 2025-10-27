from http.client import HTTPException
from sqlalchemy.orm import Session
from app.purchase.model import Purchase


class PurchaseRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    
    def create_purchase(self, purchase: Purchase) -> Purchase:
        """
        Persist a Purchase SQLAlchemy object. This should be called inside a transaction block.
        """
        with self.session.begin():
            self.session.add(purchase)
            self.session.flush()
        self.session.refresh(purchase)
        return purchase
        
        
    
        