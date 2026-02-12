import logging
from sqlalchemy.orm import Session
from sqlalchemy import func
from ferreteria_backend.database.models import Product

logger = logging.getLogger(__name__)


def search_products(
    db: Session,
    category: str,
    text: str,
    limit: int = 3
):
    """
    Busca productos activos por categoría
    matcheando texto contra nombre o descripción
    """

    logger.info(
        f"[DB] Buscando productos | category={category} | text='{text}'"
    )

    products = (
        db.query(Product)
        .filter(Product.active == True)
        .filter(Product.category == category)
        .filter(
            func.lower(Product.name).contains(text) |
            func.lower(Product.description).contains(text)
        )
        .limit(limit)
        .all()
    )

    logger.info(f"[DB] Productos encontrados: {len(products)}")
    return products

def get_products_by_category(
    db: Session,
    category: str,
    limit: int = 20
):
    logger.info(f"[DB] Trayendo productos de categoría={category}")

    return (
        db.query(Product)
        .filter(Product.active == True)
        .filter(Product.category == category)
        .limit(limit)
        .all()
    )