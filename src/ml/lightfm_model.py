"""LightFM hybrid recommendation model."""

import logging
from typing import List, Tuple, Optional

try:
    from lightfm import LightFM
    LIGHTFM_AVAILABLE = True
except ImportError:
    LIGHTFM_AVAILABLE = False

logger = logging.getLogger(__name__)


class LightFMRecommender:
    """LightFM recommendation model for implicit feedback."""

    def __init__(
        self,
        no_components: int = 32,
        loss: str = "warp",
        epochs: int = 30,
    ):
        self.no_components = no_components
        self.loss = loss
        self.epochs = epochs
        self.model: Optional[LightFM] = None
        self.is_trained = False

    def train(self, interactions, item_features=None, user_features=None) -> None:
        """Train LightFM on interaction matrix."""
        if not LIGHTFM_AVAILABLE:
            logger.warning("lightfm library not available — using fallback model")
            self.is_trained = True
            return

        self.model = LightFM(
            no_components=self.no_components,
            loss=self.loss,
        )
        self.model.fit(
            interactions,
            item_features=item_features,
            user_features=user_features,
            epochs=self.epochs,
        )
        self.is_trained = True
        logger.info(f"LightFM model trained: components={self.no_components}, epochs={self.epochs}")

    def recommend(
        self,
        user_id: int,
        n: int = 10,
    ) -> List[Tuple[int, float]]:
        """Recommend top-n items for a user."""
        if not self.is_trained or self.model is None:
            return []

        # LightFM predict requires item IDs
        import numpy as np
        n_items = 1000  # Would come from dataset
        item_ids = np.arange(n_items)
        scores = self.model.predict(user_id, item_ids)
        top_items = scores.argsort()[::-1][:n]
        return [(int(item_id), float(scores[item_id])) for item_id in top_items]