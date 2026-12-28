"""FastAPI application entry point for recommender-platform."""

from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

from src.api.routes import recommend, experiments, health, metrics as metrics_route

# --- Prometheus metrics ---
REQUEST_COUNT = Counter(
    "recommender_requests_total",
    "Total number of API requests",
    ["method", "endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "recommender_request_duration_seconds",
    "Request latency in seconds",
    ["method", "endpoint"],
)
RECOMMENDATIONS_SERVED = Counter(
    "recommender_recommendations_served_total",
    "Total number of recommendations served",
    ["model", "experiment"],
)

# --- App ---
app = FastAPI(
    title="Recommender Platform",
    description="A/B testing platform for collaborative filtering recommendations",
    version="1.0.0",
)

app.include_router(recommend.router, prefix="")
app.include_router(experiments.router, prefix="")
app.include_router(health.router, prefix="")
app.include_router(metrics_route.router, prefix="")


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy", "service": "recommender-platform"}


@app.get("/metrics")
async def prometheus_metrics():
    """Prometheus metrics endpoint."""
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )


@app.middleware("http")
async def metrics_middleware(request, call_next):
    """Track request count and latency."""
    import time

    start = time.time()
    response = await call_next(request)
    duration = time.time() - start

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url.path,
        status=response.status_code,
    ).inc()
    REQUEST_LATENCY.labels(
        method=request.method,
        endpoint=request.url.path,
    ).observe(duration)

    return response