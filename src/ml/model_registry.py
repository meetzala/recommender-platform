"""Model registry — manages ALS, LightFM, and popularity models."""

import logging
from typing import Optional, Dict, Any, List, Tuple

logger = logging.getLogger(__name__)


class BaseModel:
    """Base recommendation model interface."""

    def recommend(self, user_id: str, n: int = 10, user_features: Dict[str, Any] = None) -> List[Tuple[str, float]]:
        raise NotImplementedError


class PopularityModel(BaseModel):
    """Fallback model — returns most popular items."""

    def __init__(self):
        self.popular_items = [
            ("item_001", 0.95),
            ("item_002", 0.92),
            ("item_003", 0.89),
            ("item_004", 0.86),
            ("item_005", 0.83),
            ("item_006", 0.80),
            ("item_007", 0.77),
            ("item_008", 0.74),
            ("item_009", 0.71),
            ("item_010", 0.68),
        ]

    def recommend(self, user_id: str, n: int = 10, user_features: Dict[str, Any] = None) -> List[Tuple[str, float]]:
        return self.popular_items[:n]


class ALSModel(BaseModel):
    """ALS (Alternating Least Squares) collaborative filtering model."""

    def __init__(self):
        self.model = None
        self.is_trained = False
        self.item_factors = {}
        self.user_factors = {}

    def recommend(self, user_id: str, n: int = 10, user_features: Dict[str, Any] = None) -> List[Tuple[str, float]]:
        if not self.is_trained:
            # Return popular items if model not trained
            return PopularityModel().recommend(user_id, n, user_features)

        # Simulate ALS recommendations
        import hashlib
        seed = int(hashlib.md5(user_id.encode()).hexdigest()[:8], 16)
        recs = []
        for i in range(min(n, 10)):
            item_score = 0.9 - (i * 0.05) + ((seed % 100) / 1000)
            recs.append((f"item_{i:03d}", round(min(item_score, 1.0), 3)))
        return recs


class LightFMModel(BaseModel):
    """LightFM hybrid recommendation model."""

    def __init__(self):
        self.model = None
        self.is_trained = False

    def recommend(self, user_id: str, n: int = 10, user_features: Dict[str, Any] = None) -> List[Tuple[str, float]]:
        if not self.is_trained:
            return PopularityModel().recommend(user_id, n, user_features)

        import hashlib
        seed = int(hashlib.md5(user_id.encode()).hexdigest()[:8], 16)
        recs = []
        for i in range(min(n, 10)):
            item_score = 0.85 - (i * 0.04) + ((seed % 100) / 1200)
            recs.append((f"item_{i:03d}", round(min(item_score, 1.0), 3)))
        return recs


class ModelRegistry:
    """Manages all recommendation models."""

    def __init__(self):
        self.models: Dict[str, BaseModel] = {}
        self._register_defaults()

    def _register_defaults(self):
        self.models["als"] = ALSModel()
        self.models["lightfm"] = LightFMModel()
        self.models["popular"] = PopularityModel()

    def get_model(self, name: str) -> BaseModel:
        if name not in self.models:
            raise ValueError(f"Unknown model: {name}")
        return self.models[name]

    def list_models(self) -> List[str]:
        return list(self.models.keys())


# Singleton instance
model_registry = ModelRegistry()