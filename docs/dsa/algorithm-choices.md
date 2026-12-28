# DSA — Algorithm Choices

## 1. Collaborative Filtering: ALS (Alternating Least Squares)

**Algorithm:** Matrix factorization using alternating least squares optimization.

**Why:**
- Proven for explicit rating data (1-5 stars)
- Scales to large user-item matrices
- Well-understood convergence properties
- O(k × (m + n)) per iteration where k = factors, m = users, n = items

**Tradeoff:** Requires explicit ratings; less effective for implicit feedback.

## 2. Collaborative Filtering: LightFM

**Algorithm:** Weighted approximate-rank pairwise (WARP) loss with stochastic gradient descent.

**Why:**
- Designed for implicit feedback (clicks, views)
- Supports hybrid models (content + collaborative)
- Handles cold start better than pure ALS
- O(epochs × interactions) training time

**Tradeoff:** More hyperparameters to tune; slower convergence than ALS.

## 3. Traffic Assignment: Consistent Hashing

**Algorithm:** MD5 hash of (user_id + experiment_name) mapped to [0,1] interval, compared against cumulative traffic split.

**Why:**
- O(1) assignment per request
- Deterministic — same user always gets same variant
- No state storage required
- Even distribution with good hash function

**Tradeoff:** Cannot change assignment without changing experiment.

## 4. Statistical Testing: SPRT

**Algorithm:** Sequential Probability Ratio Test with log-likelihood ratio boundaries.

**Why:**
- Early stopping when significance reached
- Proper alpha (false positive) and beta (false negative) error control
- Fewer samples needed than fixed-sample testing

**Tradeoff:** Requires distributional assumptions; multiple looks need alpha spending correction.

## 5. Feature Lookup: Redis Hash

**Algorithm:** O(1) hash lookup with TTL-based expiration.

**Why:**
- Sub-millisecond latency
- Automatic expiration prevents stale features
- Atomic operations prevent race conditions

**Tradeoff:** Approximate TTL-based eviction; not suitable for complex queries.

## Summary Table

| Component | Algorithm | Complexity | Why Chosen |
|-----------|-----------|------------|------------|
| Explicit CF | ALS | O(k × (m+n)) per iter | Mature, explicit ratings |
| Implicit CF | LightFM | O(epochs × interactions) | Implicit feedback, hybrid |
| Traffic assignment | Consistent hashing | O(1) | Deterministic, no state |
| Statistical testing | SPRT | O(1) per look | Early stopping, error control |
| Feature lookup | Redis hash | O(1) | Sub-millisecond, TTL |