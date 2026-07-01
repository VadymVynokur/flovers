from decimal import Decimal

from pydantic import BaseModel, Field

from src.schemas.common import ORMModel


class ProductRead(ORMModel):
    id: int
    name: str
    description: str | None
    price: Decimal
    stock_quantity: int
    is_active: bool


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    description: str | None = None
    price: Decimal = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    is_active: bool = True
