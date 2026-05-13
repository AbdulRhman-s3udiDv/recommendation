import time
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.dependencies import get_current_user, get_recommender_registry
from app.models.user import User
from app.models.rating import Rating
from app.models.product import Product
from app.models.recommendation_log import RecommendationLog
from app.schemas.recommendation import RecommendationBatch, AllRecommendations, ExplainRequest
from app.services.cache_service import get_cached_recommendations, cache_recommendations
from app.services.llm_service import stream_recommendation_explanation

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


async def _get_recs(
    method: str,
    user_id: int,
    k: int,
    registry: dict,
    db: AsyncSession,
) -> RecommendationBatch:
    cached = await get_cached_recommendations(user_id, method, k)
    if cached is not None:
        cached.cached = True
        return cached

    start = time.monotonic()
    recommender = registry.get(method)
    if not recommender:
        return RecommendationBatch(
            method=method, items=[], cached=False,
            generated_at=datetime.now(timezone.utc), response_time_ms=0,
        )

    items = await recommender.recommend(user_id, k, db)
    elapsed = int((time.monotonic() - start) * 1000)

    batch = RecommendationBatch(
        method=method,
        items=items,
        cached=False,
        generated_at=datetime.now(timezone.utc),
        response_time_ms=elapsed,
    )

    await cache_recommendations(user_id, method, k, batch)

    try:
        db.add(RecommendationLog(
            user_id=user_id,
            method=method,
            product_ids=[item.product.id for item in items],
            response_time_ms=elapsed,
        ))
        await db.commit()
    except Exception as e:
        print(f"[rec-log] failed to log {method}: {e}")
        await db.rollback()

    return batch


def _make_endpoint(method_name: str):
    async def endpoint(
        k: int = Query(10, ge=1, le=50),
        current_user: User = Depends(get_current_user),
        registry: dict = Depends(get_recommender_registry),
        db: AsyncSession = Depends(get_db),
    ) -> RecommendationBatch:
        return await _get_recs(method_name, current_user.id, k, registry, db)
    return endpoint


router.add_api_route("/user-based", _make_endpoint("user_based"), methods=["GET"], response_model=RecommendationBatch)
router.add_api_route("/item-based", _make_endpoint("item_based"), methods=["GET"], response_model=RecommendationBatch)
router.add_api_route("/svd", _make_endpoint("svd"), methods=["GET"], response_model=RecommendationBatch)
router.add_api_route("/ncf", _make_endpoint("ncf"), methods=["GET"], response_model=RecommendationBatch)
router.add_api_route("/tfidf", _make_endpoint("tfidf"), methods=["GET"], response_model=RecommendationBatch)
router.add_api_route("/knowledge", _make_endpoint("knowledge"), methods=["GET"], response_model=RecommendationBatch)
router.add_api_route("/hybrid", _make_endpoint("hybrid"), methods=["GET"], response_model=RecommendationBatch)


@router.get("/all", response_model=AllRecommendations)
async def get_all_recommendations(
    k: int = Query(10, ge=1, le=50),
    current_user: User = Depends(get_current_user),
    registry: dict = Depends(get_recommender_registry),
    db: AsyncSession = Depends(get_db),
):
    methods = ["user_based", "item_based", "svd", "ncf", "tfidf", "knowledge", "hybrid"]
    batches = {}
    for method in methods:
        try:
            batch = await _get_recs(method, current_user.id, k, registry, db)
        except Exception as e:
            print(f"[recommendations/all] {method} error: {e}")
            await db.rollback()
            batch = RecommendationBatch(
                method=method, items=[], cached=False,
                generated_at=datetime.now(timezone.utc), response_time_ms=0,
            )
        batches[method] = batch

    return AllRecommendations(**batches)


@router.post("/explain")
async def explain_recommendations(
    body: ExplainRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    products_result = await db.execute(
        select(Product).where(Product.id.in_(body.product_ids))
    )
    products = [{"id": p.id, "name": p.name} for p in products_result.scalars().all()]

    ratings_result = await db.execute(
        select(Rating, Product)
        .join(Product, Rating.product_id == Product.id)
        .where(Rating.user_id == current_user.id)
        .order_by(Rating.rating.desc())
        .limit(5)
    )
    user_ratings = [
        {"product_name": p.name, "rating": float(r.rating)}
        for r, p in ratings_result.fetchall()
    ]

    async def event_stream():
        async for chunk in stream_recommendation_explanation(body.method, products, user_ratings):
            yield f"data: {chunk}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
