from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from src.models.enums import OrderStatus
from src.models.order import Order
from src.models.order_item import OrderItem


class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, order: Order) -> Order:
        self.db.add(order)
        self.db.flush()
        return order

    def list_by_user(self, user_id: int) -> list[Order]:
        stmt = (
            select(Order)
            .where(Order.user_id == user_id)
            .options(joinedload(Order.items).joinedload(OrderItem.product))
            .order_by(Order.created_at.desc())
        )
        return list(self.db.scalars(stmt).unique())

    def list_all(self, status: OrderStatus | None = None) -> list[Order]:
        stmt = select(Order).options(joinedload(Order.items).joinedload(OrderItem.product))
        if status is not None:
            stmt = stmt.where(Order.status == status)
        return list(self.db.scalars(stmt.order_by(Order.created_at.desc())).unique())

    def get(self, order_id: int) -> Order | None:
        return self.db.scalar(
            select(Order)
            .where(Order.id == order_id)
            .options(joinedload(Order.items).joinedload(OrderItem.product))
        )

    def get_item(self, item_id: int) -> OrderItem | None:
        return self.db.scalar(
            select(OrderItem)
            .where(OrderItem.id == item_id)
            .options(joinedload(OrderItem.order).joinedload(Order.items))
        )
