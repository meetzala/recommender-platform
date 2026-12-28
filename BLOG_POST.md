# Building a Recommendation A/B Testing Platform at Scale

*Collaborative filtering, feature stores, and statistical rigor for production recommendation systems.*

## The Problem

Recommendation systems are everywhere — e-commerce, streaming, social media. But building one that serves personalized recommendations at scale, with rigorous A/B testing and statistical guarantees, is harder than it looks.

Most teams deploy a single model and hope for the best. We needed something better: a platform that could run controlled experiments, measure statistical significance, and roll out winners gradually.

## Architecture

The platform consists of three layers:

1. **Feature Store (Feast + Redis)** — Online features served with sub-millisecond latency
2. **Model Serving (FastAPI)** — ALS and LightFM models behind a unified API
3. **Experimentation (A/B Framework)** — Traffic splitting, sequential testing, guardrail metrics

## Data Flow

```
User Request → A/B Assignment → Model (ALS or LightFM) → Recommendations
                                    ↓
                              Feature Lookup (Redis)
                                    ↓
                              Metrics → Prometheus → Grafana
```

## Key Technical Decisions

### ALS vs LightFM

We use both models and route traffic based on experiment assignment:

- **ALS** — Better for explicit ratings (1-5 stars), matrix factorization
- **LightFM** — Better for implicit feedback (clicks, views), hybrid (content + collaborative)

### Feature Store

Feast provides a unified feature layer. Online store (Redis) serves real-time features; offline store (Parquet/S3) serves training data.

### A/B Testing Framework

Traffic is split using sticky bucket assignment (consistent hashing by user ID). We use Sequential Probability Ratio Test (SPRT) for early stopping with proper alpha/beta error control.

## Metrics That Matter

- **CTR (Click-Through Rate)** — Primary conversion metric
- **Conversion Rate** — Business impact
- **Diversity** — Catalog coverage
- **Latency** — p99 < 200ms
- **Statistical Power** — ≥ 80% before declaring winner

## Lessons Learned

1. **Sticky assignment matters** — Users must see the same variant throughout the experiment
2. **Guardrail metrics prevent harm** — Watch for degradation in secondary metrics
3. **Feature store latency is critical** — Sub-millisecond lookup required for real-time recs
4. **Cold start needs a fallback** — New users need popular-item recommendations

## What's Next

- Contextual bandits for dynamic traffic allocation
- Deep learning models (DSSM, Two-Tower)
- Multi-armed bandit for continuous optimization
- Graph-based recommendations (item-item graphs)

The code is open source: [github.com/meetzala/recommender-platform](https://github.com/meetzala/recommender-platform)

---

*Meet Zala — ML Engineer | MLOps | GenAI | Distributed Systems*