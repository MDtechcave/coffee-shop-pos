from pydantic import BaseModel, Field
from decimal import Decimal
from datetime import datetime 

from app.schemas.order_item import OrderItemCreate, OrderItemResponse

class OrderCreate(BaseModel):
    items: list[OrderItemCreate] = Field(min_length=1)

class OrderResponse(BaseModel):
    id: int
    order_number: str
    user_id: int
    status: str
    total_amount: Decimal
    created_at: datetime
    items: list[OrderItemResponse]

model_config = {
    "from_attributes": True
}
