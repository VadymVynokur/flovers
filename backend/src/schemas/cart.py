from pydantic import BaseModel, Field

from src.schemas.common import ORMModel
from src.schemas.product import ProductRead


class CartItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=100)


class CartItemRead(ORMModel):
    id: int
    product_id: int
    quantity: int
    product: ProductRead
