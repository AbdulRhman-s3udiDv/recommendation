import asyncio
import torch
import numpy as np
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.recommenders.base import BaseRecommender
from app.schemas.recommendation import RecommendationItem
from app.schemas.product import ProductOut
from app.utils.matrix_builder import get_all_ratings_df
from app.ml.ncf_model import NCFTrainer, NCFModel
from app.ml.model_store import save_model, load_model, model_exists
from app.models.product import Product
from app.models.category import Category
from app.models.user import UserPreferredCategory
from app.config import settings

_MODEL_NAME = "ncf"


class NCFRecommender(BaseRecommender):
    def __init__(self):
        self._fitted = False
        self._model: NCFModel | None = None

    @property
    def method_name(self) -> str:
        return "ncf"

    def _train_sync(self, df):
        trainer = NCFTrainer(embedding_dim=settings.NCF_EMBEDDING_DIM)
        model = trainer.fit(df, n_epochs=settings.NCF_EPOCHS, batch_size=settings.NCF_BATCH_SIZE, lr=settings.NCF_LEARNING_RATE)
        return model

    async def fit(self, db: AsyncSession) -> None:
        df = await get_all_ratings_df(db)
        if df.empty or len(df) < 10:
            return
        model = await asyncio.to_thread(self._train_sync, df)
        save_model(model, _MODEL_NAME)
        self._model = model
        self._fitted = True

    def _infer_sync(self, model: NCFModel, user_id: int, unrated_item_ids: list[int]) -> list[tuple[int, float]]:
        if user_id not in model.user2idx:
            return []
        u_idx = model.user2idx[user_id]
        item_indices = [model.item2idx[iid] for iid in unrated_item_ids if iid in model.item2idx]
        valid_item_ids = [iid for iid in unrated_item_ids if iid in model.item2idx]

        if not item_indices:
            return []

        with torch.no_grad():
            u_tensor = torch.tensor([u_idx] * len(item_indices), dtype=torch.long)
            i_tensor = torch.tensor(item_indices, dtype=torch.long)
            scores = model(u_tensor, i_tensor).numpy()

        return sorted(zip(valid_item_ids, scores.tolist()), key=lambda x: x[1], reverse=True)

    async def recommend(self, user_id: int, k: int, db: AsyncSession) -> list[RecommendationItem]:
        if not self._fitted:
            if model_exists(_MODEL_NAME):
                self._model = load_model(_MODEL_NAME)
                self._fitted = self._model is not None
            else:
                await self.fit(db)

        if not self._fitted or self._model is None:
            return []

        # Re-fit if user wasn't in the training data
        if self._model and user_id not in self._model.user2idx:
            await self.fit(db)

        if not self._fitted or self._model is None:
            return []

        df = await get_all_ratings_df(db)
        rated_pids = set(df[df["user_id"] == user_id]["product_id"].tolist()) if not df.empty else set()
        all_item_ids = list(self._model.item2idx.keys())
        unrated = [pid for pid in all_item_ids if pid not in rated_pids]

        if not unrated:
            return []

        predictions = await asyncio.to_thread(self._infer_sync, self._model, user_id, unrated)
        if not predictions:
            return await _fallback_top_rated(user_id, rated_pids, k, db)

        top_k = predictions[:k]
        top_pids = [pid for pid, _ in top_k]
        score_map = {pid: sc for pid, sc in top_k}

        result = await db.execute(
            select(Product, Category.name.label("cat_name"))
            .outerjoin(Category, Product.category_id == Category.id)
            .where(Product.id.in_(top_pids))
        )
        product_map = {row[0].id: (row[0], row[1]) for row in result.fetchall()}

        items = []
        for pid in top_pids:
            if pid not in product_map:
                continue
            p, cat_name = product_map[pid]
            score = float(score_map.get(pid, 0))
            items.append(RecommendationItem(
                product=_to_product_out(p, cat_name),
                score=round(score, 4),
                reasoning=f"Deep learning model predicts you'll rate this {score:.0%} match",
            ))
        return items if items else await _fallback_top_rated(user_id, rated_pids, k, db)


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
