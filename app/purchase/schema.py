from typing import Any, Optional, List, Dict
from datetime import datetime
from pydantic import BaseModel, Field


class PurchaseProductItem(BaseModel):
    product_id: int 
    quantity: int 
    unit_price: Optional[float] = None 

class PurchaseCreate(BaseModel):
    customer_id: Optional[int] = None 
    products: List[PurchaseProductItem] = Field(default_factory=list)
    payment_method: str = Field(..., min_length=1) 
    promo_code_id: Optional[int] = None
    gift_card_id: Optional[int] = None
    purchase_total: Optional[float] = None  
    purchase_date: Optional[datetime] = None


class PurchaseView(BaseModel):
    id: int
    customer_id: Optional[int] = None
    promo_code_id: Optional[int] = None
    purchase_date: Optional[datetime]
    purchase_total: float
    products: List[Dict[str, Any]] = Field(default_factory=list) 
    payment_method: str
    
    model_config = dict(from_attributes=True)