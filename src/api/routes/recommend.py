"""GET /recommend/{user_id} — Get recommendations for a user."""

from fastapi import APIRouter, Query
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import time

from src.ml.model_registry import model_registry
from src.ab_testing.assignment import assignment_service
from src.ab_testing.experiment import experiment_service
from src.feature_store.client import feature_store

router = APIRouter()


class RecommendationItem(BaseModel):
    item_id: str
    score: float


class RecommendResponse(BaseModel):
    user_id: str
    model: str
    experiment: Optional[str]
    variant: Optional[str]
    recommendations: List[RecommendationItem]
    latency_ms: float


@router.get("/recommend/{user_id}", response_model=RecommendResponse)
async def recommend(
    user_id: str,
    n: int = Query(10, ge=1, le=100, description="Number of recommendations"),
):
    start = time.time()

    experiment = None
    variant = None
    try:
        exp = experiment_service.get_active_experiment()
        if exp:
            experiment = exp["name"]
            variant = assignment_service.assign(user_id, exp)
    except Exception:
        pass

    model_name = "als" if variant == "control" else "lightfm"
    if variant == "holdout":
        model_name = "popular"

    try:
        model = model_registry.get_model(model_name)
        user_features = feature_store.get_user_features(user_id)
        raw_recs = model.recommend(user_id, n=n, user_features=user_features)
    except Exception:
        model = model_registry.get_model("popular")
        raw_recs = model.recommend(user_id, n=n)
        model_name = "popular"
        experiment = None
        variant = None

    recommendations = [
        RecommendationItem(item_id=item_id, score=score)
        for item_id, score in raw_recs
    ]

    latency_ms = (time.time() - start) * 1000

    return RecommendResponse(
        user_id=user_id,
        model=model_name,
        experiment=experiment,
        variant=variant,
        recommendations=recommendations,
        latency_ms=round(latency_ms, 2),
    )


class BatchRecommendRequest(BaseModel):
    user_ids: List[str]
    n: int = Query(10, ge=1, le=100)


class BatchRecommendResponse(BaseModel):
    results: List[RecommendResponse]


@router.post("/recommend/batch", response_model=BatchRecommendResponse)
async def recommend_batch(request: BatchRecommendRequest):
    results = []
    for user_id in request.user_ids:
        result = await recommend(user_id, n=request.n)
        results.append(result)
    return BatchRecommendResponse(results=results)