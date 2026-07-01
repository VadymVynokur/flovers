from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from src.api.dependencies import require_employee
from src.db.session import get_db
from src.models.enums import OrderStatus
from src.models.user import User
from src.schemas.order import OrderItemRead, OrderItemStatusUpdate, OrderRead, OrderStatusUpdate
from src.services.orders import OrderService

router = APIRouter(prefix="/employee", tags=["employee"])


@router.get("/orders", response_model=list[OrderRead])
def list_orders(
    status_filter: OrderStatus | None = Query(default=None, alias="status"),
    _: User = Depends(require_employee),
    db: Session = Depends(get_db),
):
    return OrderService(db).list_orders(status_filter=status_filter)


@router.patch("/orders/{order_id}/status", response_model=OrderRead)
def update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    _: User = Depends(require_employee),
    db: Session = Depends(get_db),
):
    return OrderService(db).update_order_status(order_id=order_id, new_status=payload.status)


@router.patch("/orders/items/{item_id}/status", response_model=OrderItemRead)
def update_order_item_status(
    item_id: int,
    payload: OrderItemStatusUpdate,
    _: User = Depends(require_employee),
    db: Session = Depends(get_db),
):
    return OrderService(db).update_item_status(item_id=item_id, new_status=payload.status)
