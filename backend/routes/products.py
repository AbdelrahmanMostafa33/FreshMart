from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.product_schema import ProductCreate, ProductUpdate, ProductResponse
from crud import product_crud

router = APIRouter()


@router.get("", response_model=list[ProductResponse])
def list_products(
    vendor_id: int | None = Query(default=None, gt=0),
    db: Session = Depends(get_db),
):
    return product_crud.get_all_products(db, vendor_id)


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = product_crud.get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/add", response_model=ProductResponse, status_code=201)
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    if product.vendor_id is not None:
        vendor = db.query(User).filter(User.id == product.vendor_id).first()
        if vendor is None or vendor.role != "vendor":
            raise HTTPException(status_code=422, detail="vendor_id must identify a vendor")
    return product_crud.create_product(db, product)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    if "vendor_id" in product.model_fields_set and product.vendor_id is not None:
        vendor = db.query(User).filter(User.id == product.vendor_id).first()
        if vendor is None or vendor.role != "vendor":
            raise HTTPException(status_code=422, detail="vendor_id must identify a vendor")
    updated = product_crud.update_product(db, product_id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated


@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    success = product_crud.delete_product(db, product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
    if success == "ordered":
        raise HTTPException(
            status_code=409,
            detail="Products in existing orders cannot be deleted",
        )
    return {"message": "Product deleted successfully"}
