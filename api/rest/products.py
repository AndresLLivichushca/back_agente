from fastapi import APIRouter, Depends
from ..types import Product
from database import models
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/products/")
def create_product(product: Product, db: Session = Depends(get_db)):
    db_product = models.Product(
        name=product.name, 
        category=product.category,
        image_url=product.image_url, 
        description=product.description
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
