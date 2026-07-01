from decimal import Decimal

from sqlalchemy import Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.base import Base
from src.models.enums import OrderItemStatus


class OrderItem(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id", ondelete="CASCADE"), index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), index=True)
    quantity: Mapped[int] = mapped_column(nullable=False)
    price_at_time_of_order: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    status: Mapped[OrderItemStatus] = mapped_column(
        Enum(
            OrderItemStatus,
            values_callable=lambda enum: [item.value for item in enum],
            name="order_item_status",
        ),
        default=OrderItemStatus.PENDING,
        nullable=False,
        index=True,
    )

    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")
