from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.cart import Cart
from models.product import Product
from models.user import User
from schemas.cart_schema import CartAdd, CartResponse, CartUpdate
from crud import cart_crud

router = APIRouter()


# GET /cart/1 — Get cart for user with ID 1
@router.get("/{user_id}", response_model=CartResponse)
def get_cart(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    items = cart_crud.get_cart_items(db, user_id)
    total = sum(item["subtotal"] for item in items)
    return {
        "user_id": user_id,
        "items": items,
        "total": round(total, 2)
    }


# POST /cart/add — Add product to cart
@router.post("/add")
def add_to_cart(data: CartAdd, db: Session = Depends(get_db)):
    if db.query(User).filter(User.id == data.user_id).first() is None:
        raise HTTPException(status_code=404, detail="User not found")
    product = db.query(Product).filter(Product.id == data.product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    existing = (
        db.query(Cart)
        .filter(Cart.user_id == data.user_id, Cart.product_id == data.product_id)
        .first()
    )
    requested_quantity = data.quantity + (existing.quantity if existing else 0)
    if requested_quantity > product.stock:
        raise HTTPException(status_code=409, detail="Requested quantity exceeds available stock")
    item = cart_crud.add_to_cart(db, data)
    return {"message": "Item added to cart", "cart_item_id": item.id}


# PUT /cart/update — Change quantity of cart item
@router.put("/update")
def update_cart(data: CartUpdate, db: Session = Depends(get_db)):
    item = db.query(Cart).filter(Cart.id == data.cart_item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail="Cart item not found")
    product = db.query(Product).filter(Product.id == item.product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    if data.quantity > product.stock:
        raise HTTPException(status_code=409, detail="Requested quantity exceeds available stock")
    item = cart_crud.update_cart_item(db, data)
    return {
        "message": "Cart updated",
        "cart_item_id": item.id,
        "new_quantity": item.quantity
    }


# DELETE /cart/remove/3 — Remove cart item with ID 3
@router.delete("/remove/{item_id}")
def remove_from_cart(item_id: int, db: Session = Depends(get_db)):
    success = cart_crud.remove_cart_item(db, item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Cart item not found")
    return {"message": "Item removed from cart"}
