"""Popularity-based fallback model."""

import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)


class PopularityRecommender:
    """Returns most popular items as fallback."""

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

    def recommend(self, user_id: str, n: int = 10, **kwargs) -> List[Tuple[str, float]]:
        return self.popular_items[:n]