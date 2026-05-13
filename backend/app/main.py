import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.db.redis_client import init_redis, close_redis
from app.db.session import async_engine
from app.dependencies import set_recommender_registry
from app.recommenders.collaborative.user_based import UserBasedCF
from app.recommenders.collaborative.item_based import ItemBasedCF
from app.recommenders.collaborative.svd_recommender import SVDRecommender
from app.recommenders.collaborative.ncf_recommender import NCFRecommender
from app.recommenders.content_based.tfidf_recommender import TFIDFRecommender
from app.recommenders.knowledge_based.rule_engine import KnowledgeBasedRecommender
from app.recommenders.hybrid.weighted_hybrid import WeightedHybridRecommender
from app.routers import auth, users, products, ratings, recommendations, analytics, onboarding, cart, orders


async def _fit_recommenders(registry: dict):
    from app.db.session import AsyncSessionLocal
    async with AsyncSessionLocal() as db:
        for name, rec in registry.items():
            if name == "hybrid":
                continue
            try:
                await rec.fit(db)
            except Exception as e:
                print(f"[startup] Failed to fit {name}: {e}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_redis()

    user_based = UserBasedCF()
    item_based = ItemBasedCF()
    svd = SVDRecommender()
    ncf = NCFRecommender()
    tfidf = TFIDFRecommender()
    knowledge = KnowledgeBasedRecommender()

    registry = {
        "user_based": user_based,
        "item_based": item_based,
        "svd": svd,
        "ncf": ncf,
        "tfidf": tfidf,
        "knowledge": knowledge,
    }

    hybrid = WeightedHybridRecommender(sub_recommenders=registry)
    registry["hybrid"] = hybrid
    set_recommender_registry(registry)

    # Fit all recommenders in background to avoid blocking startup
    asyncio.create_task(_fit_recommenders(registry))

    yield

    await close_redis()
    await async_engine.dispose()


app = FastAPI(
    title="AIE425 Recommender System",
    description="Intelligent E-commerce Recommender System",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": str(exc)})


@app.get("/health")
async def health():
    return {"status": "ok", "version": "1.0.0"}


app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(products.router, prefix="/api/v1")
app.include_router(ratings.router, prefix="/api/v1")
app.include_router(recommendations.router, prefix="/api/v1")
app.include_router(analytics.router, prefix="/api/v1")
app.include_router(onboarding.router, prefix="/api/v1")
app.include_router(cart.router, prefix="/api/v1")
app.include_router(orders.router, prefix="/api/v1")
