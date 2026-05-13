from pydantic import BaseModel, ConfigDict, field_validator
from datetime import datetime
from app.schemas.product import ProductOut


class RatingIn(BaseModel):
    product_id: int
    rating: float

    @field_validator("rating")
    @classmethod
    def validate_rating(cls, v: float) -> float:
        if not (1.0 <= v <= 5.0):
            raise ValueError("Rating must be between 1.0 and 5.0")
        return round(v * 2) / 2


class RatingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    product_id: int
    rating: float
    created_at: datetime
    product: ProductOut | None = None
