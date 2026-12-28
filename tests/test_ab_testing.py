"""Tests for A/B testing framework."""

from src.ab_testing.assignment import assignment_service
from src.ab_testing.experiment import experiment_service


def test_assignment_deterministic():
    """Same user should get same variant."""
    exp = {"name": "test_exp", "variants": ["control", "treatment"], "traffic_split": [0.5, 0.5]}
    v1 = assignment_service.assign("user_001", exp)
    v2 = assignment_service.assign("user_001", exp)
    assert v1 == v2


def test_assignment_distribution():
    """Assignment should distribute across variants."""
    exp = {"name": "test_dist", "variants": ["control", "treatment"], "traffic_split": [0.5, 0.5]}
    variants = set()
    for i in range(100):
        v = assignment_service.assign(f"user_{i}", exp)
        variants.add(v)
    assert len(variants) == 2


def test_experiment_list():
    """Should list at least one experiment."""
    exps = experiment_service.list_experiments()
    assert len(exps) >= 1


def test_experiment_results():
    """Should return results with significance."""
    results = experiment_service.get_results("exp_001")
    assert "results" in results
    assert "significance" in results