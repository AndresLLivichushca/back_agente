from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ferreteria_backend.database.session import get_db
from ferreteria_backend.database.models import Product
from ferreteria_backend.domain.product_schemas import ProductCreate, ProductResponse

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
