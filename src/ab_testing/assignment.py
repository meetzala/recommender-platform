"""Sticky bucket assignment for A/B testing."""

import hashlib
from typing import List, Optional


class AssignmentService:
    """Assigns users to experiment variants using consistent hashing."""

    def assign(self, user_id: str, experiment: dict) -> str:
        """
        Assign a user to a variant using consistent hashing.

        Ensures the same user always gets the same variant for a given experiment.
        """
        variants = experiment.get("variants", ["control", "treatment"])
        traffic_split = experiment.get("traffic_split", [1.0 / len(variants)] * len(variants))

        # Hash user_id + experiment_name for stable assignment
        hash_input = f"{user_id}:{experiment['name']}"
        hash_value = int(hashlib.md5(hash_input.encode()).hexdigest(), 16)
        normalized = (hash_value % 10000) / 10000.0  # 0.0 to 1.0

        # Map to variant based on traffic split
        cumulative = 0.0
        for i, split in enumerate(traffic_split):
            cumulative += split
            if normalized < cumulative:
                return variants[i]

        return variants[-1]


assignment_service = AssignmentService()