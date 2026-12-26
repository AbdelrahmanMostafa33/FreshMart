from sqlalchemy.orm import Session, joinedload
from models.cart import Cart
from models.order_item import OrderItem
from models.product import Product
from schemas.product_schema import ProductCreate, ProductUpdate


def _to_response(p: Product) -> dict:
    """Convert a Product row into the response dict including vendor_name."""
    return {
        "id": p.id,
        "name": p.name,
        "description": p.description,
        "price": p.price,
        "stock": p.stock,
        "category": p.category,
        "image_url": p.image_url,
        "vendor_id": p.vendor_id,
        "vendor_name": p.vendor.name if p.vendor else None,
    }


def get_all_products(db: Session, vendor_id: int | None = None):
    query = db.query(Product).options(joinedload(Product.vendor))
    if vendor_id is not None:
        query = query.filter(Product.vendor_id == vendor_id)
    return [_to_response(product) for product in query.all()]


def get_product_by_id(db: Session, product_id: int):
    p = (
        db.query(Product)
        .options(joinedload(Product.vendor))
        .filter(Product.id == product_id)
        .first()
    )
    if not p:
        return None
    return _to_response(p)


def create_product(db: Session, product: ProductCreate):
    db_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        category=product.category,
        image_url=product.image_url,
        vendor_id=product.vendor_id,
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return _to_response(db_product)


def update_product(db: Session, product_id: int, product: ProductUpdate):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        return None
    update_data = product.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_product, key, value)
    db.commit()
    db.refresh(db_product)
    return _to_response(db_product)


def delete_product(db: Session, product_id: int):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        return False
    if db.query(OrderItem).filter(OrderItem.product_id == product_id).first():
        return "ordered"
    db.query(Cart).filter(Cart.product_id == product_id).delete(synchronize_session=False)
    db.delete(db_product)
    db.commit()
    return True
