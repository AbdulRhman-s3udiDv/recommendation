from datetime import datetime
from sqlalchemy import Integer, String, Boolean, Numeric, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.category import Base


class UserPreferredCategory(Base):
    __tablename__ = "user_preferred_categories"

    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("categories.id", ondelete="CASCADE"), primary_key=True)

    user: Mapped["User"] = relationship("User", back_populates="preferred_categories")
    category: Mapped["Category"] = relationship("Category", back_populates="preferred_by")


class UserPreferredBrand(Base):
    __tablename__ = "user_preferred_brands"

    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    brand: Mapped[str] = mapped_column(String(100), primary_key=True)

    user: Mapped["User"] = relationship("User", back_populates="preferred_brands")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    display_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    onboarding_complete: Mapped[bool] = mapped_column(Boolean, default=False)
    budget_min: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    budget_max: Mapped[float] = mapped_column(Numeric(10, 2), default=10000)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    ratings: Mapped[list["Rating"]] = relationship("Rating", back_populates="user")
    preferred_categories: Mapped[list[UserPreferredCategory]] = relationship(
        "UserPreferredCategory", back_populates="user", cascade="all, delete-orphan"
    )
    preferred_brands: Mapped[list[UserPreferredBrand]] = relationship(
        "UserPreferredBrand", back_populates="user", cascade="all, delete-orphan"
    )
