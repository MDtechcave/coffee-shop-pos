from pydantic import BaseModel, Field
from decimal import Decimal

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(ge=1)


class OrderItemResponse(BaseModel):
    id: int
    order_id: int
    product_id: int
    quantity: int 
    unit_price: Decimal


    model_config = {
        "from_attributes": True
    }
