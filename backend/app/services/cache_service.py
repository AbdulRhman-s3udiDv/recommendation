import json
from datetime import datetime
from app.db.redis_client import cache_set, cache_get, cache_delete_pattern
from app.schemas.recommendation import RecommendationBatch
from app.config import settings


def _rec_key(user_id: int, method: str, k: int) -> str:
    return f"rec:{method}:{user_id}:{k}"

_COORDS_KEY = "sim_coords:all"
_METRICS_KEY = "eval_metrics:all"


async def get_cached_recommendations(user_id: int, method: str, k: int) -> RecommendationBatch | None:
    raw = await cache_get(_rec_key(user_id, method, k))
    if raw is None:
        return None
    try:
        return RecommendationBatch.model_validate(raw)
    except Exception:
        return None


async def cache_recommendations(user_id: int, method: str, k: int, batch: RecommendationBatch) -> None:
    if not batch.items:
        return
    data = json.loads(batch.model_dump_json())
    await cache_set(_rec_key(user_id, method, k), data, ttl=settings.REC_CACHE_TTL)


async def invalidate_user_cache(user_id: int) -> None:
    await cache_delete_pattern(f"rec:*:{user_id}:*")


async def get_cached_coords() -> list | None:
    return await cache_get(_COORDS_KEY)


async def cache_coords(coords: list) -> None:
    await cache_set(_COORDS_KEY, coords, ttl=settings.SIMILARITY_COORDS_CACHE_TTL)


async def get_cached_metrics() -> dict | None:
    return await cache_get(_METRICS_KEY)


async def cache_metrics(metrics: dict) -> None:
    await cache_set(_METRICS_KEY, metrics, ttl=21600)
