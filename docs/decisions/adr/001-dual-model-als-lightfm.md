# ADR 001 — Dual Model: ALS + LightFM

## Status

Accepted

## Context

The recommender platform needs to support different types of feedback data. ALS works well with explicit ratings (1-5 stars), while LightFM excels at implicit feedback (clicks, views, purchases). Using a single model type limits the types of recommendations we can serve.

## Decision

Support both ALS (via `implicit` library) and LightFM models in a dual-model architecture. Traffic is routed to models based on A/B experiment assignment.

## Alternatives Considered

| Option | Pros | Cons | Why Not |
|--------|------|------|---------|
| ALS only | Mature, well-understood | Poor for implicit feedback | Limited use cases |
| LightFM only | Hybrid, implicit + explicit | More complex to tune | Less mature ecosystem |
| Dual model (ALS + LightFM) | Best of both, A/B testable | More models to maintain | **Chosen** |

## Consequences

### Positive
- Can serve both explicit and implicit feedback use cases
- A/B testing between model types provides empirical evidence
- Fallback to popularity model if primary fails

### Negative
- Two models to train, deploy, and monitor
- More complex model registry
- Increased memory footprint

## Mitigation

- Shared feature store reduces duplication
- Popularity fallback ensures availability
- Model registry abstracts model selection

## Review Date

2027-01-15