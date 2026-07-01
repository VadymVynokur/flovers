from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.api.dependencies import require_customer
from src.db.session import get_db
from src.models.user import User
from src.schemas.order import OrderRead
from src.services.orders import OrderService

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
def checkout(current_user: User = Depends(require_customer), db: Session = Depends(get_db)):
    return OrderService(db).checkout(current_user)


@router.get("/my", response_model=list[OrderRead])
def list_my_orders(current_user: User = Depends(require_customer), db: Session = Depends(get_db)):
    return OrderService(db).list_my_orders(current_user)
