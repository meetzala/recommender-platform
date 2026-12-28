# ADR 004 — Sticky Bucket Assignment

## Status

Accepted

## Context

In A/B testing, users must see the same variant throughout the experiment. If a user sees different variants on different requests, the experiment results are invalid and user experience is poor.

## Decision

Use consistent hashing (MD5 of user_id + experiment_name) for sticky bucket assignment. Users are deterministically mapped to variants based on traffic split.

## Alternatives Considered

| Option | Pros | Cons | Why Not |
|--------|------|------|---------|
| Sticky bucket hashing | Deterministic, no storage needed | Cannot change assignment mid-experiment | **Chosen** |
| Random assignment | Simple | User sees different variants | Invalidates experiment |
| Database-backed assignment | Flexible, changeable | Additional lookup latency, state management | Over-engineering |

## Consequences

### Positive
- Users see consistent variants
- No database lookup for assignment
- Deterministic and reproducible

### Negative
- Cannot reassign users mid-experiment
- Uneven splits possible with small user bases
- Hash collisions rare but possible

## Mitigation

- Use large hash space (MD5 → 10000 buckets)
- Monitor variant distribution for skew
- Allow manual override for specific users

## Review Date

2027-04-15