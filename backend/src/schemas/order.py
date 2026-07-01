from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel

from src.models.enums import OrderItemStatus, OrderStatus
from src.schemas.common import ORMModel
from src.schemas.product import ProductRead


class OrderItemRead(ORMModel):
    id: int
    product_id: int
    quantity: int
    price_at_time_of_order: Decimal
    status: OrderItemStatus
    product: ProductRead


class OrderRead(ORMModel):
    id: int
    user_id: int
    total_price: Decimal
    status: OrderStatus
    created_at: datetime
    items: list[OrderItemRead]


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class OrderItemStatusUpdate(BaseModel):
    status: OrderItemStatus
