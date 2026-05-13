import numpy as np
import pandas as pd
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sklearn.metrics.pairwise import cosine_similarity

from app.recommenders.base import BaseRecommender
from app.schemas.recommendation import RecommendationItem
from app.schemas.product import ProductOut
from app.utils.matrix_builder import build_rating_matrix
from app.models.product import Product
from app.models.category import Category
from app.models.user import UserPreferredCategory


class ItemBasedCF(BaseRecommender):
    def __init__(self):
        self._fitted = False
        self._pivot: pd.DataFrame | None = None
        self._item_sim: np.ndarray | None = None
        self._user_id_map: dict[int, int] = {}
        self._product_ids: list[int] = []
        self._product_id_map: dict[int, int] = {}

    @property
    def method_name(self) -> str:
        return "item_based"

    async def fit(self, db: AsyncSession) -> None:
        pivot, user_id_map, product_id_map = await build_rating_matrix(db)
        if pivot.empty:
            return
        self._pivot = pivot
        self._user_id_map = user_id_map
        self._product_id_map = product_id_map
        self._product_ids = list(pivot.columns)
        item_matrix = pivot.fillna(0).T.values
        self._item_sim = cosine_similarity(item_matrix)
        self._fitted = True

    async def recommend(self, user_id: int, k: int, db: AsyncSession) -> list[RecommendationItem]:
        if not self._fitted or self._pivot is None:
            await self.fit(db)
        if not self._fitted:
            return []

        if user_id not in self._user_id_map:
            # Model is stale — re-fit with current data
            await self.fit(db)
        if user_id not in self._user_id_map:
            return await _fallback_top_rated(user_id, set(), k, db)

        user_idx = self._user_id_map[user_id]
        user_row = self._pivot.fillna(0).iloc[user_idx]

        rated = {
            pid: float(rating)
            for pid, rating in zip(self._product_ids, user_row.values)
            if rating >= 3.5
        }
        unrated = set(pid for pid, v in zip(self._product_ids, user_row.values) if v == 0)

        if not rated:
            return await _fallback_top_rated(user_id, set(), k, db)

        candidate_scores: dict[int, float] = {}
        candidate_sources: dict[int, tuple[str, float]] = {}

        for liked_pid, user_rating in rated.items():
            if liked_pid not in self._product_id_map:
                continue
            liked_idx = self._product_id_map[liked_pid]
            sim_scores = self._item_sim[liked_idx]
            for cand_pid in unrated:
                if cand_pid not in self._product_id_map:
                    continue
                cand_idx = self._product_id_map[cand_pid]
                sim = sim_scores[cand_idx]
                if sim > 0:
                    contribution = sim * user_rating
                    if contribution > candidate_scores.get(cand_pid, 0):
                        candidate_scores[cand_pid] = contribution
                        candidate_sources[cand_pid] = (liked_pid, user_rating)

        sorted_pids = sorted(candidate_scores, key=candidate_scores.__getitem__, reverse=True)[:k]
        if not sorted_pids:
            all_rated = set(pid for pid, v in zip(self._product_ids, user_row.values) if v > 0)
            return await _fallback_top_rated(user_id, all_rated, k, db)

        all_pids = sorted_pids + list({src[0] for src in candidate_sources.values() if isinstance(src[0], int)})
        result = await db.execute(
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.id.in_(all_pids))
        )
        product_map = {row[0].id: (row[0], row[1]) for row in result.fetchall()}

        max_score = max(candidate_scores[pid] for pid in sorted_pids)
        items = []
        for pid in sorted_pids:
            if pid not in product_map:
                continue
            p, cat_name = product_map[pid]
            score = candidate_scores[pid] / max_score if max_score > 0 else 0
            source_pid, source_rating = candidate_sources.get(pid, (None, 0))
            if source_pid and source_pid in product_map:
                source_name = product_map[source_pid][0].name
                reasoning = f"Similar to '{source_name}' which you rated {source_rating:.0f}/5"
            else:
                reasoning = f"Similar to products you highly rated (score: {score:.0%})"

            items.append(RecommendationItem(
                product=_to_product_out(p, cat_name),
                score=round(score, 4),
                reasoning=reasoning,
            ))
        return items


async def _fallback_top_rated(user_id: int, exclude_pids: set, k: int, db: AsyncSession) -> list[RecommendationItem]:
    pref_result = await db.execute(
        select(UserPreferredCategory.category_id).where(UserPreferredCategory.user_id == user_id)
    )
    pref_cats = {r[0] for r in pref_result.fetchall()}

    q = (
        select(Product, Category.name.label("cat_name"))
        .outerjoin(Category, Product.category_id == Category.id)
        .where(Product.is_active == True, Product.id.notin_(exclude_pids))
        .order_by(Product.avg_rating.desc())
        .limit(k)
    )
    if pref_cats:
        q = (
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.is_active == True, Product.id.notin_(exclude_pids), Product.category_id.in_(pref_cats))
            .order_by(Product.avg_rating.desc())
            .limit(k)
        )
    rows = (await db.execute(q)).fetchall()
    return [
        RecommendationItem(
            product=_to_product_out(row[0], row[1]),
            score=round(float(row[0].avg_rating or 3.0) / 5.0, 4),
            reasoning="Top-rated product matching your preferences",
        )
        for row in rows
    ]


def _to_product_out(p: Product, cat_name: str | None) -> ProductOut:
    return ProductOut(
        id=p.id, name=p.name, description=p.description, price=float(p.price),
        brand=p.brand, category_id=p.category_id, category_name=cat_name,
        tags=p.tags or [], image_url=p.image_url, avg_rating=float(p.avg_rating or 0),
        rating_count=p.rating_count or 0, is_active=p.is_active, created_at=p.created_at,
    )
