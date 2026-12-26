from pydantic import BaseModel, ConfigDict, Field
from typing import List, Literal, Optional
from datetime import datetime


# Used when customer clicks "Place Order"
class CheckoutRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    user_id: int = Field(gt=0)
    shipping_address: str = Field(min_length=5, max_length=500)
    payment_method: Literal["COD"] = "COD"


# Used inside OrderResponse to show each item
class OrderItemResponse(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    price_at_purchase: float

    model_config = ConfigDict(from_attributes=True)


# Used when returning the full order to Flutter
class OrderResponse(BaseModel):
    id: int
    user_id: int
    total_amount: float
    status: str
    payment_method: str
    shipping_address: Optional[str] = None
    created_at: datetime
    items: List[OrderItemResponse] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)
