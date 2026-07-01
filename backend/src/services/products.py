from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.models.product import Product
from src.repositories.products import ProductRepository


class ProductService:
    def __init__(self, db: Session):
        self.products = ProductRepository(db)

    def list_active(self, skip: int = 0, limit: int = 20) -> list[Product]:
        return self.products.list_active(skip=skip, limit=limit)

    def get_active(self, product_id: int) -> Product:
        product = self.products.get_active(product_id)
        if product is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        return product
