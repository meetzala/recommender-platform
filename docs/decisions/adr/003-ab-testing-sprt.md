# ADR 003 — A/B Testing with SPRT

## Status

Accepted

## Context

The platform needs to run controlled experiments to compare recommendation models. Traditional fixed-sample A/B testing requires pre-determining sample size and waiting for it to complete, which can be slow. We need early stopping capability with proper statistical guarantees.

## Decision

Use Sequential Probability Ratio Test (SPRT) for A/B testing with sticky bucket assignment for traffic splitting.

## Alternatives Considered

| Option | Pros | Cons | Why Not |
|--------|------|------|---------|
| Fixed sample testing | Simple, well-understood | No early stopping, slow decisions | Too slow |
| Bayesian A/B testing | Intuitive, continuous | More complex priors, harder to explain | Team familiarity |
| SPRT | Early stopping, error control | Requires assumptions about distributions | **Chosen** |

## Consequences

### Positive
- Early stopping when significance reached
- Proper alpha/beta error control
- Faster experiment iteration

### Negative
- Requires distributional assumptions
- More complex to implement and explain
- Multiple looks increase false positive risk (mitigated by alpha spending)

## Mitigation

- Bonferroni correction for multiple comparisons
- Guardrail metrics to catch degradation
- Power analysis before experiment start

## Review Date

2027-03-15