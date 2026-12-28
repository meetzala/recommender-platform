# Limitations

This document describes the known limitations of the recommender-platform.

## 1. Cold Start Problem

**Limitation:** New users and new items have no interaction history, so collaborative filtering cannot generate personalized recommendations.

**Impact:** New users receive generic/popular recommendations until sufficient interaction data is collected.

**Forward-looking:** Implement content-based fallback for cold start; collect explicit feedback during onboarding.

## 2. Model Staleness

**Limitation:** ALS and LightFM models are trained offline and may become stale as user preferences evolve.

**Impact:** Recommendation quality degrades over time without retraining.

**Forward-looking:** Implement online retraining pipeline; monitor model drift; schedule periodic retraining jobs.

## 3. Single Region Deployment

**Limitation:** Reference deployment targets a single AWS region.

**Impact:** No cross-region failover; regional outage affects the entire platform.

**Forward-looking:** Multi-region active-active deployment.

## 4. A/B Test Duration

**Limitation:** Statistical significance requires sufficient sample size; early stopping may lead to false positives.

**Impact:** Experiments may need to run for days or weeks to reach significance.

**Forward-looking:** Implement sequential testing with proper alpha spending; power analysis before experiment start.

## 5. Feature Store Consistency

**Limitation:** Feast online store (Redis) and offline store may temporarily diverge during feature updates.

**Impact:** Online recommendations may use slightly stale features.

**Forward-looking:** Implement feature versioning; add consistency checks.

## 6. No Real-time Model Updates

**Limitation:** Models do not update in real-time from user feedback; retraining is batch-oriented.

**Impact:** Immediate feedback (e.g., "not interested") is not reflected until next retraining.

**Forward-looking:** Implement online learning or frequent micro-batch retraining.

## 7. Limited Diversity Controls

**Limitation:** Current implementation focuses on relevance; diversity and serendipity are not explicitly optimized.

**Impact:** Recommendations may be too similar (filter bubble).

**Forward-looking:** Add diversity constraints; MMR (Maximal Marginal Relevance) re-ranking.