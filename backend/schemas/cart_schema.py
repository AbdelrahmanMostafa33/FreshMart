from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


# Used when ADDING item to cart
class CartAdd(BaseModel):
    user_id: int = Field(gt=0)
    product_id: int = Field(gt=0)
    quantity: int = Field(default=1, gt=0)


# Used when UPDATING cart item quantity
class CartUpdate(BaseModel):
    cart_item_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


# Used when RETURNING cart data to Flutter
class CartItemResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    stock: int
    product_name: str
    product_price: float
    product_image: Optional[str] = None   
    subtotal: float
    model_config = ConfigDict(from_attributes=True)


class CartResponse(BaseModel):
    user_id: int
    items: list[CartItemResponse]
    total: float
