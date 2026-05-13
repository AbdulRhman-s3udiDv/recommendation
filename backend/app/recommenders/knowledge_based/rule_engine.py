from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.recommenders.base import BaseRecommender
from app.schemas.recommendation import RecommendationItem
from app.schemas.product import ProductOut
from app.models.product import Product
from app.models.category import Category
from app.models.user import User, UserPreferredCategory, UserPreferredBrand
from app.models.rating import Rating


class KnowledgeBasedRecommender(BaseRecommender):
    @property
    def method_name(self) -> str:
        return "knowledge"

    async def fit(self, db: AsyncSession) -> None:
        self._fitted = True

    async def recommend(self, user_id: int, k: int, db: AsyncSession) -> list[RecommendationItem]:
        self._fitted = True

        user_result = await db.execute(select(User).where(User.id == user_id))
        user = user_result.scalar_one_or_none()
        if not user:
            return []

        pref_cat_result = await db.execute(
            select(UserPreferredCategory.category_id).where(UserPreferredCategory.user_id == user_id)
        )
        preferred_cat_ids = {row[0] for row in pref_cat_result.fetchall()}

        pref_brand_result = await db.execute(
            select(UserPreferredBrand.brand).where(UserPreferredBrand.user_id == user_id)
        )
        preferred_brands = {row[0].lower() for row in pref_brand_result.fetchall()}

        rated_result = await db.execute(
            select(Rating.product_id).where(Rating.user_id == user_id)
        )
        rated_pids = {row[0] for row in rated_result.fetchall()}

        budget_min = float(user.budget_min or 0)
        budget_max = float(user.budget_max or 10000)

        products_result = await db.execute(
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.is_active == True)
            .where(Product.id.notin_(rated_pids))
        )
        rows = products_result.fetchall()

        scored = []
        for row in rows:
            p, cat_name = row[0], row[1]
            price = float(p.price or 0)

            budget_score = 1.0 if budget_min <= price <= budget_max else 0.3
            category_score = 1.0 if p.category_id in preferred_cat_ids else 0.2
            brand_score = 1.0 if (p.brand or "").lower() in preferred_brands else 0.3
            rating_score = float(p.avg_rating or 0) / 5.0

            final_score = (
                0.30 * budget_score
                + 0.35 * category_score
                + 0.20 * brand_score
                + 0.15 * rating_score
            )

            reasons = []
            if budget_min <= price <= budget_max:
                reasons.append(f"fits your ${budget_min:.0f}–${budget_max:.0f} budget")
            if p.category_id in preferred_cat_ids:
                reasons.append(f"in your preferred {cat_name or 'category'}")
            if (p.brand or "").lower() in preferred_brands:
                reasons.append(f"by your preferred brand {p.brand}")
            reasoning = (
                "Recommended because it " + " and ".join(reasons)
                if reasons
                else f"Highly rated product (avg {p.avg_rating:.1f}/5)"
            )

            scored.append((p, cat_name, final_score, reasoning))

        scored.sort(key=lambda x: x[2], reverse=True)
        top_k = scored[:k]

        return [
            RecommendationItem(
                product=_to_product_out(p, cat_name),
                score=round(score, 4),
                reasoning=reasoning,
            )
            for p, cat_name, score, reasoning in top_k
        ]


def _to_product_out(p: Product, cat_name: str | None) -> ProductOut:
    return ProductOut(
        id=p.id, name=p.name, description=p.description, price=float(p.price),
        brand=p.brand, category_id=p.category_id, category_name=cat_name,
        tags=p.tags or [], image_url=p.image_url, avg_rating=float(p.avg_rating or 0),
        rating_count=p.rating_count or 0, is_active=p.is_active, created_at=p.created_at,
    )
