"""Tests for recommendation models."""

from src.ml.model_registry import model_registry


def test_model_registry():
    """Model registry should return models."""
    als = model_registry.get_model("als")
    assert als is not None

    lightfm = model_registry.get_model("lightfm")
    assert lightfm is not None

    popular = model_registry.get_model("popular")
    assert popular is not None


def test_model_recommend():
    """Models should return recommendations."""
    model = model_registry.get_model("als")
    recs = model.recommend("user_001", n=5)
    assert len(recs) <= 5
    for item_id, score in recs:
        assert isinstance(item_id, str)
        assert isinstance(score, float)


def test_popularity_fallback():
    """Popularity model should return fixed items."""
    model = model_registry.get_model("popular")
    recs = model.recommend("user_new", n=3)
    assert len(recs) == 3