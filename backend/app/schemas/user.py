from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime


class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    slug: str
    icon: str | None = None


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str
    display_name: str | None = None
    is_active: bool
    onboarding_complete: bool
    budget_min: float
    budget_max: float
    created_at: datetime
    preferred_category_ids: list[int] = []
    preferred_brand_names: list[str] = []


class UserUpdate(BaseModel):
    display_name: str | None = None


class PreferenceIn(BaseModel):
    budget_min: float = 0
    budget_max: float = 10000
    category_ids: list[int] = []
    brand_names: list[str] = []


class UserActivityStats(BaseModel):
    ratings_count: int
    avg_rating: float
    unique_categories: int
    top_category: str | None = None
    category_breakdown: dict[str, int] = {}
