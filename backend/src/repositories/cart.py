from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from src.models.cart_item import CartItem


class CartRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_by_user(self, user_id: int) -> list[CartItem]:
        stmt = (
            select(CartItem)
            .where(CartItem.user_id == user_id)
            .options(joinedload(CartItem.product))
            .order_by(CartItem.id)
        )
        return list(self.db.scalars(stmt))

    def get_by_id_for_user(self, item_id: int, user_id: int) -> CartItem | None:
        return self.db.scalar(
            select(CartItem).where(CartItem.id == item_id, CartItem.user_id == user_id)
        )

    def get_by_user_and_product(self, user_id: int, product_id: int) -> CartItem | None:
        return self.db.scalar(
            select(CartItem).where(CartItem.user_id == user_id, CartItem.product_id == product_id)
        )

    def add(self, cart_item: CartItem) -> CartItem:
        self.db.add(cart_item)
        self.db.flush()
        return cart_item

    def delete(self, cart_item: CartItem) -> None:
        self.db.delete(cart_item)

    def clear_for_user(self, user_id: int) -> None:
        for item in self.list_by_user(user_id):
            self.db.delete(item)
