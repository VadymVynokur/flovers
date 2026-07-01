from decimal import Decimal

from src.core.security import hash_password
from src.db.session import SessionLocal
from src.models.enums import UserRole
from src.models.product import Product
from src.models.user import User
from src.repositories.products import ProductRepository
from src.repositories.users import UserRepository


def seed() -> None:
    db = SessionLocal()
    try:
        users = UserRepository(db)
        products = ProductRepository(db)

        if users.get_by_email("employee@flowers.local") is None:
            db.add(
                User(
                    email="employee@flowers.local",
                    password_hash=hash_password("employee123"),
                    role=UserRole.EMPLOYEE,
                )
            )

        sample_products = [
            Product(
                name="Spring Harmony",
                description="Tulips, lisianthus, and fresh greenery.",
                price=Decimal("39.90"),
                stock_quantity=25,
            ),
            Product(
                name="Rose Classic",
                description="A balanced bouquet of red roses.",
                price=Decimal("54.50"),
                stock_quantity=18,
            ),
            Product(
                name="Pastel Morning",
                description="Soft seasonal flowers in pastel tones.",
                price=Decimal("47.00"),
                stock_quantity=20,
            ),
        ]
        existing_names = {product.name for product in products.list_active(limit=100)}
        for product in sample_products:
            if product.name not in existing_names:
                products.create(product)

        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed()
