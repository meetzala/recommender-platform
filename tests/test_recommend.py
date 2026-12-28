"""Tests for the recommendation API."""

from fastapi.testclient import TestClient
from src.main import app


client = TestClient(app)


def test_health_endpoint():
    """Health check should return 200."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_metrics_endpoint():
    """Prometheus metrics should return 200."""
    response = client.get("/metrics")
    assert response.status_code == 200


def test_recommend_endpoint():
    """Recommendation endpoint should return valid response."""
    response = client.get("/recommend/user_001?n=5")
    assert response.status_code == 200
    data = response.json()
    assert "user_id" in data
    assert "model" in data
    assert "recommendations" in data
    assert "latency_ms" in data
    assert len(data["recommendations"]) <= 5


def test_recommend_batch_endpoint():
    """Batch recommendation endpoint should return results."""
    response = client.post("/recommend/batch", json={
        "user_ids": ["user_001", "user_002"],
        "n": 5,
    })
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert len(data["results"]) == 2


def test_experiments_endpoint():
    """Experiments endpoint should return list."""
    response = client.get("/experiments")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_experiment_results_endpoint():
    """Experiment results endpoint should return stats."""
    response = client.get("/experiments/exp_001/results")
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert "significance" in data