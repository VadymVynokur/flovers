from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from src.api.dependencies import require_customer
from src.db.session import get_db
from src.models.user import User
from src.schemas.cart import CartItemCreate, CartItemRead
from src.services.cart import CartService

router = APIRouter(prefix="/cart", tags=["cart"])


@router.get("", response_model=list[CartItemRead])
def get_cart(current_user: User = Depends(require_customer), db: Session = Depends(get_db)):
    return CartService(db).list_cart(current_user)


@router.post("", response_model=CartItemRead, status_code=status.HTTP_201_CREATED)
def add_to_cart(
    payload: CartItemCreate,
    current_user: User = Depends(require_customer),
    db: Session = Depends(get_db),
):
    return CartService(db).add_item(current_user, payload.product_id, payload.quantity)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_from_cart(
    item_id: int,
    current_user: User = Depends(require_customer),
    db: Session = Depends(get_db),
):
    CartService(db).remove_item(current_user, item_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
