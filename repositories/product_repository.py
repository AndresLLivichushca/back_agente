from sqlalchemy import or_
from sqlalchemy.orm import Session
from ferreteria_backend.database.models import Product
import logging

logger = logging.getLogger(__name__)


class ProductRepository:

    @staticmethod
    def search_by_text(db: Session, query: str):
        terms = query.lower().split()

        conditions = []

        for term in terms:
            conditions.append(Product.name.ilike(f"%{term}%"))
            conditions.append(Product.description.ilike(f"%{term}%"))
            conditions.append(Product.category.ilike(f"%{term}%"))
            conditions.append(Product.brand.ilike(f"%{term}%"))

        q = db.query(Product).filter(or_(*conditions))

        results = q.all()
        logger.info(f"🔍 Search '{query}' → {len(results)} results")

        return results
