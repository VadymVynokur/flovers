from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.models.enums import OrderItemStatus, OrderStatus
from src.models.order import Order
from src.models.order_item import OrderItem
from src.models.user import User
from src.repositories.cart import CartRepository
from src.repositories.orders import OrderRepository


class OrderService:
    def __init__(self, db: Session):
        self.db = db
        self.cart = CartRepository(db)
        self.orders = OrderRepository(db)

    def checkout(self, user: User) -> Order:
        cart_items = self.cart.list_by_user(user.id)
        if not cart_items:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cart is empty")

        total = Decimal("0.00")
        order_items: list[OrderItem] = []
        for cart_item in cart_items:
            product = cart_item.product
            if not product.is_active:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Product {product.id} is no longer available",
                )
            if product.stock_quantity < cart_item.quantity:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for product {product.id}",
                )
            product.stock_quantity -= cart_item.quantity
            line_total = product.price * cart_item.quantity
            total += line_total
            order_items.append(
                OrderItem(
                    product_id=product.id,
                    quantity=cart_item.quantity,
                    price_at_time_of_order=product.price,
                )
            )

        order = Order(user_id=user.id, total_price=total, items=order_items)
        self.orders.create(order)
        self.cart.clear_for_user(user.id)
        self.db.commit()
        self.db.refresh(order)
        return order

    def list_my_orders(self, user: User) -> list[Order]:
        return self.orders.list_by_user(user.id)

    def list_orders(self, status_filter: OrderStatus | None = None) -> list[Order]:
        return self.orders.list_all(status=status_filter)

    def update_order_status(self, order_id: int, new_status: OrderStatus) -> Order:
        order = self.orders.get(order_id)
        if order is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
        order.status = new_status
        self.db.commit()
        self.db.refresh(order)
        return order

    def update_item_status(self, item_id: int, new_status: OrderItemStatus) -> OrderItem:
        item = self.orders.get_item(item_id)
        if item is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order item not found")
        item.status = new_status

        order = item.order
        if new_status == OrderItemStatus.ASSEMBLING and order.status == OrderStatus.PENDING:
            order.status = OrderStatus.IN_PROGRESS
        if order.items and all(order_item.status == OrderItemStatus.READY for order_item in order.items):
            order.status = OrderStatus.READY

        self.db.commit()
        self.db.refresh(item)
        return item
