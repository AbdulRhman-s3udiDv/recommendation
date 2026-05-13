import asyncio
import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.recommenders.base import BaseRecommender
from app.schemas.recommendation import RecommendationItem
from app.schemas.product import ProductOut
from app.utils.matrix_builder import get_all_ratings_df
from app.models.product import Product
from app.models.category import Category
from app.config import settings


class SVDRecommender(BaseRecommender):
    def __init__(self):
        self._fitted = False
        self._reconstructed: np.ndarray | None = None
        self._user_idx: dict[int, int] = {}
        self._product_idx: dict[int, int] = {}
        self._product_ids: list[int] = []
        self._trained_user_ids: set[int] = set()
        self._global_mean: float = 3.0

    @property
    def method_name(self) -> str:
        return "svd"

    def _fit_sync(self, df: pd.DataFrame):
        users = df["user_id"].unique()
        products = df["product_id"].unique()
        user_idx = {int(u): i for i, u in enumerate(users)}
        product_idx = {int(p): j for j, p in enumerate(products)}

        matrix = np.zeros((len(users), len(products)))
        for _, row in df.iterrows():
            matrix[user_idx[int(row["user_id"])], product_idx[int(row["product_id"])]] = row["rating"]

        n_components = min(settings.SVD_N_FACTORS, min(matrix.shape) - 1, 100)
        svd = TruncatedSVD(n_components=max(1, n_components), random_state=42)
        transformed = svd.fit_transform(matrix)
        reconstructed = np.clip(svd.inverse_transform(transformed), 1.0, 5.0)

        return reconstructed, user_idx, product_idx, [int(p) for p in products], set(int(u) for u in users), float(df["rating"].mean())

    async def fit(self, db: AsyncSession) -> None:
        df = await get_all_ratings_df(db)
        if df.empty:
            return
        (self._reconstructed, self._user_idx, self._product_idx,
         self._product_ids, self._trained_user_ids, self._global_mean) = await asyncio.to_thread(self._fit_sync, df)
        self._fitted = True

    def _predict_sync(self, user_id: int, unrated_pids: list[int]) -> list[tuple[int, float]]:
        user_row = self._user_idx.get(user_id)
        predictions = []
        for pid in unrated_pids:
            prod_col = self._product_idx.get(pid)
            if user_row is not None and prod_col is not None:
                est = float(self._reconstructed[user_row, prod_col])
            else:
                est = self._global_mean
            predictions.append((pid, est))
        return sorted(predictions, key=lambda x: x[1], reverse=True)

    async def recommend(self, user_id: int, k: int, db: AsyncSession) -> list[RecommendationItem]:
        if not self._fitted:
            await self.fit(db)
        if not self._fitted or self._reconstructed is None:
            return []

        # Re-fit if user wasn't in the training data
        if user_id not in self._trained_user_ids:
            await self.fit(db)

        df = await get_all_ratings_df(db)
        rated_pids = set(df[df["user_id"] == user_id]["product_id"].tolist()) if not df.empty else set()

        # Use ALL active products so we're not limited to products seen in training data
        all_pids_result = await db.execute(select(Product.id).where(Product.is_active == True))
        all_pids = [row[0] for row in all_pids_result.fetchall()]
        unrated = [pid for pid in all_pids if pid not in rated_pids]

        if not unrated:
            return []

        predictions = await asyncio.to_thread(self._predict_sync, user_id, unrated)
        top_k = predictions[:k]
        top_pids = [pid for pid, _ in top_k]
        pred_map = {pid: est for pid, est in top_k}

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
            est = pred_map[pid]
            score = round((est - 1.0) / 4.0, 4)
            items.append(RecommendationItem(
                product=_to_product_out(p, cat_name),
                score=score,
                reasoning=f"Predicted rating: {est:.1f}/5 based on your taste profile",
            ))
        return items


def _to_product_out(p: Product, cat_name: str | None) -> ProductOut:
    return ProductOut(
        id=p.id, name=p.name, description=p.description, price=float(p.price),
        brand=p.brand, category_id=p.category_id, category_name=cat_name,
        tags=p.tags or [], image_url=p.image_url, avg_rating=float(p.avg_rating or 0),
        rating_count=p.rating_count or 0, is_active=p.is_active, created_at=p.created_at,
    )
