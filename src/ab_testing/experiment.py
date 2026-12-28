"""A/B experiment management with statistical significance testing."""

import logging
import math
from datetime import datetime, timezone
from typing import List, Optional, Dict, Any

logger = logging.getLogger(__name__)


class ExperimentService:
    """Manages A/B experiments and computes statistical significance."""

    def __init__(self):
        self.experiments: List[dict] = []
        self._seed_default_experiment()

    def _seed_default_experiment(self):
        """Seed a default ALS vs LightFM experiment."""
        self.experiments.append({
            "id": "exp_001",
            "name": "als_vs_lightfm",
            "description": "Compare ALS vs LightFM recommendation quality",
            "status": "running",
            "variants": ["control", "treatment"],
            "traffic_split": [0.5, 0.5],
            "created_at": datetime.now(timezone.utc).isoformat(),
            "started_at": datetime.now(timezone.utc).isoformat(),
            "metrics": {
                "control": {"ctr": 0.042, "users": 5000, "conversions": 210},
                "treatment": {"ctr": 0.048, "users": 5000, "conversions": 240},
            },
        })

    def list_experiments(self) -> List[dict]:
        """List all experiments."""
        return self.experiments

    def get_active_experiment(self) -> Optional[dict]:
        """Get the currently active experiment."""
        for exp in self.experiments:
            if exp["status"] == "running":
                return exp
        return None

    def create_experiment(
        self,
        name: str,
        description: Optional[str] = None,
        variants: List[str] = None,
        traffic_split: List[float] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> dict:
        """Create a new experiment."""
        if variants is None:
            variants = ["control", "treatment"]
        if traffic_split is None:
            traffic_split = [1.0 / len(variants)] * len(variants)

        if abs(sum(traffic_split) - 1.0) > 0.001:
            raise ValueError("Traffic split must sum to 1.0")

        if len(variants) != len(traffic_split):
            raise ValueError("Variants and traffic_split must have same length")

        exp_id = f"exp_{len(self.experiments) + 1:03d}"
        experiment = {
            "id": exp_id,
            "name": name,
            "description": description,
            "status": "running",
            "variants": variants,
            "traffic_split": traffic_split,
            "created_at": start_date or datetime.now(timezone.utc).isoformat(),
            "started_at": start_date or datetime.now(timezone.utc).isoformat(),
            "ended_at": end_date,
            "metrics": {},
        }
        self.experiments.append(experiment)
        return experiment

    def get_results(self, exp_id: str) -> dict:
        """Get experiment results with statistical significance."""
        exp = None
        for e in self.experiments:
            if e["id"] == exp_id or e["name"] == exp_id:
                exp = e
                break

        if not exp:
            raise ValueError(f"Experiment not found: {exp_id}")

        metrics = exp.get("metrics", {})
        results = {
            "experiment_id": exp_id,
            "name": exp["name"],
            "status": exp["status"],
            "variants": exp["variants"],
            "traffic_split": exp["traffic_split"],
            "results": {},
            "significance": None,
            "recommendation": None,
        }

        for variant in exp["variants"]:
            variant_metrics = metrics.get(variant, {})
            results["results"][variant] = {
                "ctr": variant_metrics.get("ctr", 0.0),
                "users": variant_metrics.get("users", 0),
                "conversions": variant_metrics.get("conversions", 0),
            }

        # Compute statistical significance (simplified SPRT)
        if len(exp["variants"]) == 2:
            v1, v2 = exp["variants"]
            m1 = metrics.get(v1, {})
            m2 = metrics.get(v2, {})

            p1 = m1.get("ctr", 0.0)
            p2 = m2.get("ctr", 0.0)
            n1 = m1.get("users", 0)
            n2 = m2.get("users", 0)

            if n1 > 0 and n2 > 0:
                # Two-proportion z-test
                p_pool = (p1 * n1 + p2 * n2) / (n1 + n2)
                se = math.sqrt(p_pool * (1 - p_pool) * (1 / n1 + 1 / n2))
                if se > 0:
                    z = (p2 - p1) / se
                    # Approximate two-tailed p-value
                    p_value = 2 * (1 - self._normal_cdf(abs(z)))

                    results["significance"] = {
                        "z_score": round(z, 4),
                        "p_value": round(p_value, 4),
                        "statistically_significant": p_value < 0.05,
                        "lift": round((p2 - p1) / p1 * 100, 2) if p1 > 0 else 0,
                    }

                    if p_value < 0.05:
                        winner = v2 if p2 > p1 else v1
                        results["recommendation"] = f"Declare {winner} as winner (p={p_value:.4f})"
                    else:
                        results["recommendation"] = "Continue experiment — insufficient evidence"

        return results

    def _normal_cdf(self, x: float) -> float:
        """Approximate standard normal CDF."""
        return 0.5 * (1 + math.erf(x / math.sqrt(2)))

    def rollback(self, exp_id: str) -> dict:
        """Rollback experiment — route all traffic to control variant."""
        exp = None
        for e in self.experiments:
            if e["id"] == exp_id or e["name"] == exp_id:
                exp = e
                break

        if not exp:
            raise ValueError(f"Experiment not found: {exp_id}")

        exp["status"] = "rolled_back"
        exp["traffic_split"] = [1.0] + [0.0] * (len(exp["variants"]) - 1)

        return {
            "experiment_id": exp_id,
            "status": "rolled_back",
            "message": "All traffic routed to control variant",
        }


# Singleton instance
experiment_service = ExperimentService()