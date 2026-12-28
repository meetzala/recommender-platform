# ADR 002 — Feature Store with Feast

## Status

Accepted

## Context

The platform needs to serve user and item features to models with low latency. Features include user demographics, item categories, interaction history, and context. These features need to be available both for online serving and offline training.

## Decision

Use Feast as the feature store with Redis as the online store and Parquet/S3 as the offline store.

## Alternatives Considered

| Option | Pros | Cons | Why Not |
|--------|------|------|---------|
| Feast + Redis | Unified feature layer, versioning, online/offline | Additional dependency | **Chosen** |
| Direct DB queries | Simple, no extra infra | Higher latency, no versioning | Too slow for real-time |
| In-memory cache | Fast, simple | No persistence, no sharing | Not production-ready |

## Consequences

### Positive
- Sub-millisecond feature lookup
- Feature versioning and lineage
- Consistent features for training and serving
- Rich ecosystem of feature transformations

### Negative
- Additional infrastructure to operate
- Feature store complexity
- Potential inconsistency between online/offline stores

## Mitigation

- Redis with persistence for online store
- Scheduled materialization jobs for offline store
- Feature freshness monitoring

## Review Date

2027-02-15