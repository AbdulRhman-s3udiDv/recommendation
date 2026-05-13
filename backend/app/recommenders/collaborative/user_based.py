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


class UserBasedCF(BaseRecommender):
    def __init__(self):
        self._fitted = False
        self._pivot: pd.DataFrame | None = None
        self._user_sim: np.ndarray | None = None
        self._user_id_map: dict[int, int] = {}
        self._product_ids: list[int] = []

    @property
    def method_name(self) -> str:
        return "user_based"

    async def fit(self, db: AsyncSession) -> None:
        pivot, user_id_map, _ = await build_rating_matrix(db)
        if pivot.empty:
            return
        self._pivot = pivot
        self._user_id_map = user_id_map
        self._product_ids = list(pivot.columns)
        matrix = pivot.fillna(0).values
        self._user_sim = cosine_similarity(matrix)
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
        sim_scores = self._user_sim[user_idx]

        # Get top-10 similar users (excluding self)
        top_user_indices = np.argsort(sim_scores)[::-1][1:11]

        pivot_filled = self._pivot.fillna(0)
        user_row = pivot_filled.iloc[user_idx]
        rated_product_ids = set(
            pid for pid, val in zip(self._product_ids, user_row.values) if val > 0
        )

        candidate_scores: dict[int, float] = {}
        for uid_idx in top_user_indices:
            sim = sim_scores[uid_idx]
            if sim <= 0:
                continue
            neighbor_row = pivot_filled.iloc[uid_idx]
            for pid, rating in zip(self._product_ids, neighbor_row.values):
                if pid not in rated_product_ids and rating >= 3.5:
                    candidate_scores[pid] = candidate_scores.get(pid, 0) + sim * rating

        sorted_pids = sorted(candidate_scores, key=candidate_scores.__getitem__, reverse=True)[:k]
        if not sorted_pids:
            return await _fallback_top_rated(user_id, rated_product_ids, k, db)

        result = await db.execute(
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.id.in_(sorted_pids))
        )
        rows = {row[0].id: row for row in result.fetchall()}

        items = []
        max_score = max(candidate_scores[pid] for pid in sorted_pids)
        for pid in sorted_pids:
            if pid not in rows:
                continue
            p, cat_name = rows[pid][0], rows[pid][1]
            score = candidate_scores[pid] / max_score if max_score > 0 else 0
            product_out = _to_product_out(p, cat_name)
            items.append(RecommendationItem(
                product=product_out,
                score=round(score, 4),
                reasoning=f"Users with similar taste also loved this product (similarity: {score:.0%})",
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
        id=p.id,
        name=p.name,
        description=p.description,
        price=float(p.price),
        brand=p.brand,
        category_id=p.category_id,
        category_name=cat_name,
        tags=p.tags or [],
        image_url=p.image_url,
        avg_rating=float(p.avg_rating or 0),
        rating_count=p.rating_count or 0,
        is_active=p.is_active,
        created_at=p.created_at,
    )
