"""ALS (Alternating Least Squares) model training and serving."""

import logging
from typing import List, Tuple, Optional

try:
    from implicit.als import AlternatingLeastSquares
    IMPLICIT_AVAILABLE = True
except ImportError:
    IMPLICIT_AVAILABLE = False

logger = logging.getLogger(__name__)


class ALSRecommender:
    """ALS collaborative filtering using the implicit library."""

    def __init__(
        self,
        factors: int = 50,
        regularization: float = 0.01,
        iterations: int = 20,
    ):
        self.factors = factors
        self.regularization = regularization
        self.iterations = iterations
        self.model: Optional[AlternatingLeastSquares] = None
        self.is_trained = False

    def train(self, user_item_matrix) -> None:
        """Train ALS on user-item interaction matrix."""
        if not IMPLICIT_AVAILABLE:
            logger.warning("implicit library not available — using fallback model")
            self.is_trained = True
            return

        self.model = AlternatingLeastSquares(
            factors=self.factors,
            regularization=self.regularization,
            iterations=self.iterations,
        )
        self.model.fit(user_item_matrix)
        self.is_trained = True
        logger.info(f"ALS model trained: factors={self.factors}, iterations={self.iterations}")

    def recommend(
        self,
        user_id: int,
        n: int = 10,
        filter_items: List[int] = None,
    ) -> List[Tuple[int, float]]:
        """Recommend top-n items for a user."""
        if not self.is_trained or self.model is None:
            return []

        recs = self.model.recommend(user_id, user_item_matrix=None, N=n, filter_items=filter_items)
        return [(int(item_id), float(score)) for item_id, score in recs]