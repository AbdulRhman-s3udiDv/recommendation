from sqlalchemy.ext.asyncio import AsyncSession

from app.recommenders.base import BaseRecommender
from app.schemas.recommendation import RecommendationItem
from app.config import settings


class WeightedHybridRecommender(BaseRecommender):
    def __init__(self, sub_recommenders: dict[str, BaseRecommender]):
        self._sub = sub_recommenders
        self._weights = {
            "user_based": settings.HYBRID_WEIGHT_USER_BASED,
            "item_based": settings.HYBRID_WEIGHT_ITEM_BASED,
            "svd": settings.HYBRID_WEIGHT_SVD,
            "ncf": settings.HYBRID_WEIGHT_NCF,
            "tfidf": settings.HYBRID_WEIGHT_TFIDF,
            "knowledge": settings.HYBRID_WEIGHT_KNOWLEDGE,
        }

    @property
    def method_name(self) -> str:
        return "hybrid"

    async def fit(self, db: AsyncSession) -> None:
        self._fitted = True

    async def recommend(self, user_id: int, k: int, db: AsyncSession) -> list[RecommendationItem]:
        self._fitted = True
        fetch_k = k * 3

        method_results: dict[str, list[RecommendationItem]] = {}
        for name, rec in self._sub.items():
            if name == "hybrid":
                continue
            try:
                result = await rec.recommend(user_id, fetch_k, db)
                method_results[name] = result if result is not None else []
            except Exception:
                method_results[name] = []

        borda_scores: dict[int, float] = {}
        product_map: dict[int, RecommendationItem] = {}
        contributing_methods: dict[int, int] = {}

        for method_name, items in method_results.items():
            weight = self._weights.get(method_name, 0.1)
            for rank, item in enumerate(items):
                pid = item.product.id
                borda_score = weight * (1.0 / (rank + 1))
                borda_scores[pid] = borda_scores.get(pid, 0) + borda_score
                contributing_methods[pid] = contributing_methods.get(pid, 0) + 1
                if pid not in product_map:
                    product_map[pid] = item

        if not borda_scores:
            return []

        max_score = max(borda_scores.values())
        sorted_pids = sorted(borda_scores, key=borda_scores.__getitem__, reverse=True)[:k]

        items = []
        for pid in sorted_pids:
            if pid not in product_map:
                continue
            original = product_map[pid]
            norm_score = borda_scores[pid] / max_score if max_score > 0 else 0
            n_methods = contributing_methods.get(pid, 1)
            items.append(RecommendationItem(
                product=original.product,
                score=round(norm_score, 4),
                reasoning=f"Recommended by {n_methods} algorithms with combined score {norm_score:.0%}",
            ))
        return items
