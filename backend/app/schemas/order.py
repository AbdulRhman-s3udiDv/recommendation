from __future__ import annotations
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from app.schemas.product import ProductOut


class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    product_id: int
    quantity: int
    price_at_purchase: float
    product: ProductOut


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    status: str
    total_amount: float
    created_at: datetime
    items: list[OrderItemOut]
