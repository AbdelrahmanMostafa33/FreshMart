from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.order_schema import CheckoutRequest, OrderResponse
from crud import order_crud

router = APIRouter()


# POST /orders/checkout — Place order
@router.post("/checkout", response_model=OrderResponse)
def checkout(data: CheckoutRequest, db: Session = Depends(get_db)):
    order, error = order_crud.checkout(db, data)
    if error:
        status_code = 404 if error == "User not found" else 409
        raise HTTPException(status_code=status_code, detail=error)

    # Get full order with items to return to Flutter
    result = order_crud.get_order_with_items(db, order.id)
    return result
