from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.db import get_session  
from app.purchase.service import PurchaseService
from app.purchase.schema import PurchaseView

router = APIRouter(prefix="/purchases", tags=["Purchases"])

@router.post("", response_model=PurchaseView, status_code=status.HTTP_201_CREATED)
def create_purchase(payload: dict, db: Session = Depends(get_session)) -> PurchaseView:
    return PurchaseService(db).create_purchase(payload)
