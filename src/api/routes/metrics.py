"""GET /metrics — Application metrics."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/metrics")
async def metrics():
    return {
        "service": "recommender-platform",
        "version": "1.0.0",
        "models": ["als", "lightfm", "popular"],
        "endpoints": [
            "/recommend/{user_id}",
            "/recommend/batch",
            "/experiments",
            "/health",
            "/metrics",
        ],
    }