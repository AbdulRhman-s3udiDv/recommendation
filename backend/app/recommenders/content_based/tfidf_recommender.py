import asyncio
import numpy as np
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.recommenders.base import BaseRecommender
from app.schemas.recommendation import RecommendationItem
from app.schemas.product import ProductOut
from app.models.product import Product
from app.models.category import Category
from app.models.rating import Rating
from app.models.user import UserPreferredCategory


class TFIDFRecommender(BaseRecommender):
    def __init__(self):
        self._fitted = False
        self._vectorizer: TfidfVectorizer | None = None
        self._tfidf_matrix = None
        self._product_ids: list[int] = []
        self._product_cache: dict[int, dict] = {}

    @property
    def method_name(self) -> str:
        return "tfidf"

    def _fit_sync(self, corpus, product_ids):
        vectorizer = TfidfVectorizer(max_features=5000, stop_words="english", ngram_range=(1, 2))
        tfidf_matrix = vectorizer.fit_transform(corpus)
        return vectorizer, tfidf_matrix

    async def fit(self, db: AsyncSession) -> None:
        result = await db.execute(
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.is_active == True)
        )
        rows = result.fetchall()
        if not rows:
            return

        corpus = []
        self._product_ids = []
        self._product_cache = {}

        for row in rows:
            p, cat_name = row[0], row[1]
            text = f"{p.name} {p.description or ''} {p.brand or ''} {cat_name or ''} {' '.join(p.tags or [])}"
            corpus.append(text)
            self._product_ids.append(p.id)
            self._product_cache[p.id] = {
                "product": p,
                "cat_name": cat_name,
                "tags": p.tags or [],
                "category_id": p.category_id,
            }

        self._vectorizer, self._tfidf_matrix = await asyncio.to_thread(self._fit_sync, corpus, self._product_ids)
        self._fitted = True

    async def recommend(self, user_id: int, k: int, db: AsyncSession) -> list[RecommendationItem]:
        if not self._fitted:
            await self.fit(db)
        if not self._fitted or self._vectorizer is None:
            return []

        # Get rated products with ratings
        result = await db.execute(
            select(Rating.product_id, Rating.rating).where(Rating.user_id == user_id)
        )
        rated = {row[0]: float(row[1]) for row in result.fetchall()}

        if not rated:
            # Fallback for new users: top-rated products from their preferred categories
            pref_result = await db.execute(
                select(UserPreferredCategory.category_id).where(UserPreferredCategory.user_id == user_id)
            )
            pref_cats = {r[0] for r in pref_result.fetchall()}
            q = (
                select(Product, Category.name.label("cat_name"))
                .outerjoin(Category, Product.category_id == Category.id)
                .where(Product.is_active == True)
                .order_by(Product.avg_rating.desc())
                .limit(k)
            )
            if pref_cats:
                q = (
                    select(Product, Category.name.label("cat_name"))
                    .outerjoin(Category, Product.category_id == Category.id)
                    .where(Product.is_active == True, Product.category_id.in_(pref_cats))
                    .order_by(Product.avg_rating.desc())
                    .limit(k)
                )
            rows = (await db.execute(q)).fetchall()
            return [
                RecommendationItem(
                    product=_to_product_out(row[0], row[1]),
                    score=round(float(row[0].avg_rating or 3.0) / 5.0, 4),
                    reasoning=f"Top-rated in your preferred {row[1] or 'category'}",
                )
                for row in rows
            ]

        rated_indices = [self._product_ids.index(pid) for pid in rated if pid in self._product_ids]
        if not rated_indices:
            return []

        # Weighted average TF-IDF vector
        rated_matrix = self._tfidf_matrix[rated_indices]
        weights = np.array([list(rated.values())[i] if i < len(rated) else 1.0 for i in range(len(rated_indices))])
        weights = weights / weights.sum()
        user_profile = np.asarray(rated_matrix.multiply(weights[:, None]).sum(axis=0))

        scores = cosine_similarity(user_profile, self._tfidf_matrix)[0]

        unrated_indices = [i for i, pid in enumerate(self._product_ids) if pid not in rated]
        if not unrated_indices:
            return []

        unrated_scores = [(i, float(scores[i])) for i in unrated_indices]
        top_k = sorted(unrated_scores, key=lambda x: x[1], reverse=True)[:k]

        items = []
        for idx, score in top_k:
            pid = self._product_ids[idx]
            if pid not in self._product_cache:
                continue
            cached = self._product_cache[pid]
            p = cached["product"]
            cat_name = cached["cat_name"]
            tags = cached["tags"]
            shared_tags = [t for t in tags if any(t in (self._product_cache.get(rp, {}).get("tags", [])) for rp in rated)]
            tag_str = ", ".join(shared_tags[:2]) if shared_tags else (tags[0] if tags else "similar")
            reasoning = f"Matches your interest in {cat_name or 'this'} products with {tag_str} features"

            items.append(RecommendationItem(
                product=_to_product_out(p, cat_name),
                score=round(score, 4),
                reasoning=reasoning,
            ))
        return items


def _to_product_out(p: Product, cat_name: str | None) -> ProductOut:
    return ProductOut(
        id=p.id, name=p.name, description=p.description, price=float(p.price),
        brand=p.brand, category_id=p.category_id, category_name=cat_name,
        tags=p.tags or [], image_url=p.image_url, avg_rating=float(p.avg_rating or 0),
        rating_count=p.rating_count or 0, is_active=p.is_active, created_at=p.created_at,
    )
