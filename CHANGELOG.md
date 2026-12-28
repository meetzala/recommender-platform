# Changelog

## [1.0.0] — Week 9-10: Recommender A/B Platform

### Added
- FastAPI recommendation API with /recommend, /recommend/batch endpoints
- ALS collaborative filtering model (implicit library)
- LightFM hybrid recommendation model
- Feast feature store with Redis online store
- A/B testing framework with sticky bucket assignment
- Sequential Probability Ratio Test (SPRT) for early stopping
- Gradual rollout (1% → 10% → 50% → 100%)
- Guardrail metrics (diversity, coverage, latency)
- Prometheus + Grafana monitoring
- k6 load testing
- C4 architecture diagrams, ADRs, DSA analysis
- Docker + docker-compose for local deployment
- AWS ECS task definition
- GitHub Actions CI/CD pipelines
- Limitations document
- Blog post

## [0.1.0] — Foundation

### Added
- Project structure and configuration
- Basic recommendation endpoint