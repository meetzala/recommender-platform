"""Sequential Probability Ratio Test (SPRT) for early stopping."""

import math
from typing import Tuple


def sprt_boundaries(alpha: float = 0.05, beta: float = 0.20) -> Tuple[float, float]:
    """
    Compute SPRT decision boundaries.

    Returns (accept_H0_boundary, reject_H0_boundary) for log-likelihood ratio.
    """
    A = (1 - beta) / alpha  # Upper boundary
    B = beta / (1 - alpha)  # Lower boundary
    return math.log(B), math.log(A)


def sprt_update(
    log_likelihood_ratio: float,
    alpha: float = 0.05,
    beta: float = 0.20,
) -> str:
    """
    Update SPRT and return decision.

    Returns: "accept_H0", "reject_H0", or "continue"
    """
    lower, upper = sprt_boundaries(alpha, beta)

    if log_likelihood_ratio <= lower:
        return "accept_H0"
    elif log_likelihood_ratio >= upper:
        return "reject_H0"
    else:
        return "continue"