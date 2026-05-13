import json
from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.dependencies import get_current_user, get_recommender_registry
from app.models.user import User
from app.models.rating import Rating
from app.models.product import Product
from app.models.category import Category
from app.schemas.recommendation import EvalMetrics, AlgorithmComparison
from app.schemas.user import UserActivityStats
from app.services.cache_service import get_cached_metrics, cache_metrics
from app.recommenders.evaluation.metrics import evaluate_all_recommenders

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/metrics")
async def get_metrics(
    _: User = Depends(get_current_user),
    registry: dict = Depends(get_recommender_registry),
    db: AsyncSession = Depends(get_db),
):
    cached = await get_cached_metrics()
    if cached is not None:
        return cached

    metrics_dict = await evaluate_all_recommenders(registry, db)
    result = {k: v.model_dump() for k, v in metrics_dict.items()}
    await cache_metrics(result)
    return result


@router.get("/comparison", response_model=list[AlgorithmComparison])
async def get_comparison(
    _: User = Depends(get_current_user),
    registry: dict = Depends(get_recommender_registry),
    db: AsyncSession = Depends(get_db),
):
    cached = await get_cached_metrics()
    if cached is None:
        metrics_dict = await evaluate_all_recommenders(registry, db)
        cached = {k: v.model_dump() for k, v in metrics_dict.items()}
        await cache_metrics(cached)

    rows = []
    for method, m in cached.items():
        rows.append(AlgorithmComparison(
            method=method,
            rmse=m["rmse"],
            precision_at_5=m["precision_at_5"],
            recall_at_5=m["recall_at_5"],
            f1_at_5=m["f1_at_5"],
        ))

    return sorted(rows, key=lambda x: x.f1_at_5, reverse=True)


@router.get("/user-activity", response_model=UserActivityStats)
async def get_user_activity(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    stats_result = await db.execute(
        select(func.count(Rating.id), func.avg(Rating.rating))
        .where(Rating.user_id == current_user.id)
    )
    count, avg = stats_result.first()
    count = int(count or 0)
    avg = float(avg or 0)

    cat_result = await db.execute(
        select(Category.name, func.count(Rating.id).label("cnt"))
        .join(Product, Rating.product_id == Product.id)
        .join(Category, Product.category_id == Category.id)
        .where(Rating.user_id == current_user.id)
        .group_by(Category.name)
        .order_by(func.count(Rating.id).desc())
    )
    cat_rows = cat_result.fetchall()
    unique_cats = len(cat_rows)
    top_cat = cat_rows[0][0] if cat_rows else None

    category_breakdown = {row[0]: row[1] for row in cat_rows}

    return UserActivityStats(
        ratings_count=count,
        avg_rating=round(avg, 2),
        unique_categories=unique_cats,
        top_category=top_cat,
        category_breakdown=category_breakdown,
    )
