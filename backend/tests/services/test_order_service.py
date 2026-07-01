from decimal import Decimal

from src.models.cart_item import CartItem
from src.models.enums import OrderItemStatus, OrderStatus
from src.models.product import Product
from src.models.user import User
from src.services.orders import OrderService


def test_checkout_creates_order_and_clears_cart(db_session):
    user = User(email="customer@example.com", password_hash="hash")
    product = Product(name="Rose Classic", price=Decimal("10.00"), stock_quantity=5, is_active=True)
    db_session.add_all([user, product])
    db_session.flush()
    db_session.add(CartItem(user_id=user.id, product_id=product.id, quantity=2))
    db_session.commit()

    order = OrderService(db_session).checkout(user)

    assert order.total_price == Decimal("20.00")
    assert order.status == OrderStatus.PENDING
    assert len(order.items) == 1
    assert product.stock_quantity == 3
    assert OrderService(db_session).cart.list_by_user(user.id) == []


def test_all_ready_items_move_order_to_ready(db_session):
    user = User(email="customer@example.com", password_hash="hash")
    product = Product(name="Rose Classic", price=Decimal("10.00"), stock_quantity=5, is_active=True)
    db_session.add_all([user, product])
    db_session.flush()
    db_session.add(CartItem(user_id=user.id, product_id=product.id, quantity=1))
    db_session.commit()
    order = OrderService(db_session).checkout(user)
    item = order.items[0]

    updated_item = OrderService(db_session).update_item_status(item.id, OrderItemStatus.READY)

    assert updated_item.status == OrderItemStatus.READY
    assert updated_item.order.status == OrderStatus.READY
