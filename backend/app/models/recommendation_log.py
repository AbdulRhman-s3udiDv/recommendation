from datetime import datetime
from sqlalchemy import Integer, String, ForeignKey, DateTime, ARRAY, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.category import Base


class RecommendationLog(Base):
    __tablename__ = "recommendation_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    method: Mapped[str] = mapped_column(String(50), nullable=False)
    product_ids: Mapped[list[int] | None] = mapped_column(ARRAY(Integer), nullable=True)
    response_time_ms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    fetched_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    user: Mapped["User"] = relationship("User")
