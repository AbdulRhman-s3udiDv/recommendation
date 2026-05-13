from pydantic import BaseModel
from datetime import datetime
from app.schemas.product import ProductOut


class RecommendationItem(BaseModel):
    product: ProductOut
    score: float
    reasoning: str


class RecommendationBatch(BaseModel):
    method: str
    items: list[RecommendationItem]
    cached: bool = False
    generated_at: datetime
    response_time_ms: int = 0


class AllRecommendations(BaseModel):
    user_based: RecommendationBatch | None = None
    item_based: RecommendationBatch | None = None
    svd: RecommendationBatch | None = None
    ncf: RecommendationBatch | None = None
    tfidf: RecommendationBatch | None = None
    knowledge: RecommendationBatch | None = None
    hybrid: RecommendationBatch | None = None


class EvalMetrics(BaseModel):
    rmse: float
    precision_at_5: float
    recall_at_5: float
    f1_at_5: float


class AlgorithmComparison(BaseModel):
    method: str
    rmse: float
    precision_at_5: float
    recall_at_5: float
    f1_at_5: float


class ExplainRequest(BaseModel):
    method: str
    product_ids: list[int]
