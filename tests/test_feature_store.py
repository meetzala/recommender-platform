"""Tests for feature store."""

from src.feature_store.client import feature_store


def test_get_user_features():
    """Should return empty dict for unknown user."""
    features = feature_store.get_user_features("unknown_user")
    assert isinstance(features, dict)


def test_set_and_get_user_features():
    """Should set and get user features."""
    feature_store.set_user_features("test_user", {"age": 25, "country": "US"})
    features = feature_store.get_user_features("test_user")
    assert features.get("age") == 25
    assert features.get("country") == "US"