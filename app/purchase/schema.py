from typing import Optional, List, Dict
from datetime import datetime
from pydantic import BaseModel, Field


class PurchaseProductItem(BaseModel):
    product_id: int = Field(..., ge=1)
    quantity: int = Field(..., ge=1)


class PurchaseCreate(BaseModel):
    customer_id: int = Field(..., ge=1)
    products: List[PurchaseProductItem] = Field(..., min_length=1)
    payment_method: str = Field(..., min_length=1) 
    promo_code_id: Optional[int] = None
    gift_card_id: Optional[int] = None  
    purchase_date: Optional[datetime] = None


class PurchaseView(BaseModel):
    id: int
    customer_id: int
    promo_code_id: Optional[int]
    purchase_date: Optional[datetime]
    purchase_total: float
    products: List[Dict[str, int]]  
    payment_method: str
    
    model_config = dict(from_attributes=True)