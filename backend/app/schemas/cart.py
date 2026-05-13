from __future__ import annotations
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from app.schemas.product import ProductOut


class CartItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    product_id: int
    quantity: int
    added_at: datetime
    product: ProductOut


class CartOut(BaseModel):
    items: list[CartItemOut]
    total: float
    item_count: int


class AddToCartRequest(BaseModel):
    product_id: int
    quantity: int = 1


class UpdateCartItemRequest(BaseModel):
    quantity: int
