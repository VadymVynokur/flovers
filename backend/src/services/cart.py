from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.models.cart_item import CartItem
from src.models.user import User
from src.repositories.cart import CartRepository
from src.repositories.products import ProductRepository


class CartService:
    def __init__(self, db: Session):
        self.db = db
        self.cart = CartRepository(db)
        self.products = ProductRepository(db)

    def list_cart(self, user: User) -> list[CartItem]:
        return self.cart.list_by_user(user.id)

    def add_item(self, user: User, product_id: int, quantity: int) -> CartItem:
        product = self.products.get_active(product_id)
        if product is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        if product.stock_quantity < quantity:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient stock")

        cart_item = self.cart.get_by_user_and_product(user.id, product_id)
        if cart_item:
            new_quantity = cart_item.quantity + quantity
            if product.stock_quantity < new_quantity:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient stock")
            cart_item.quantity = new_quantity
        else:
            cart_item = self.cart.add(CartItem(user_id=user.id, product_id=product_id, quantity=quantity))

        self.db.commit()
        self.db.refresh(cart_item)
        return cart_item

    def remove_item(self, user: User, item_id: int) -> None:
        cart_item = self.cart.get_by_id_for_user(item_id, user.id)
        if cart_item is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cart item not found")
        self.cart.delete(cart_item)
        self.db.commit()
