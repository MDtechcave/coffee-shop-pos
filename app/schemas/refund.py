from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime

class RefundCreate(BaseModel):
    payment_id: int
    amount: Decimal = Field(gt=0)
    reason: str = Field(min_length=1, max_length=255)

class RefundResponse(BaseModel):
    id: int
    payment_id: int
    amount: decimal
    refund_method: str | None
    reason: str
    requested_by: int
    approved_by: int | None
    refund_status: str
    created_at: datetime

model_config = {
    "from_attributes": True
}


