from sqlalchemy import select
from sqlalchemy.orm import Session

from src.models.product import Product


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_active(self, skip: int = 0, limit: int = 20) -> list[Product]:
        stmt = (
            select(Product)
            .where(Product.is_active.is_(True))
            .order_by(Product.id)
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(stmt))

    def get_active(self, product_id: int) -> Product | None:
        return self.db.scalar(
            select(Product).where(Product.id == product_id, Product.is_active.is_(True))
        )

    def create(self, product: Product) -> Product:
        self.db.add(product)
        self.db.flush()
        return product
