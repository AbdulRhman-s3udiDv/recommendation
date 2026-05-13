from abc import ABC, abstractmethod
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.recommendation import RecommendationItem


class BaseRecommender(ABC):
    _fitted: bool = False

    @abstractmethod
    async def fit(self, db: AsyncSession) -> None: ...

    @abstractmethod
    async def recommend(
        self, user_id: int, k: int, db: AsyncSession
    ) -> list[RecommendationItem]: ...

    @property
    @abstractmethod
    def method_name(self) -> str: ...
