from pydantic import BaseModel, ConfigDict
from datetime import datetime


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    description: str | None = None
    price: float
    brand: str | None = None
    category_id: int | None = None
    category_name: str | None = None
    tags: list[str] = []
    image_url: str | None = None
    avg_rating: float = 0.0
    rating_count: int = 0
    is_active: bool = True
    created_at: datetime | None = None


class ProductFilter(BaseModel):
    category_id: int | None = None
    brand: str | None = None
    min_price: float | None = None
    max_price: float | None = None
    page: int = 1
    limit: int = 20


class PaginatedProducts(BaseModel):
    items: list[ProductOut]
    total: int
    page: int
    limit: int
    pages: int
