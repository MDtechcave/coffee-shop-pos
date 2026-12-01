from pydantic import BaseModel, Field
from datetime import datetime
from decimal import Decimal

class PaymentCreate(BaseModel):
    order_id: int
    amount: decimal
    payment_method: str

class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: decimal
    payment_method: str
    payment_status: str
    created_at: datetime

model_config = {
    "from_attributes": True
}
