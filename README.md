# recommender-platform

Recommendation A/B Testing Platform with collaborative filtering models, feature store, and experimentation framework.

## Overview

Production-grade recommender system serving collaborative filtering recommendations via REST API. Features ALS (Alternating Least Squares) and LightFM models, Feast feature store, A/B testing framework with statistical significance guardrails, and gradual rollout (1% → 100%).

## Architecture

```
User Request → API → A/B Assignment → Model Selection → Recommendation → Response
                                    ↓
                              Feature Store (Redis)
                                    ↓
                              Metrics → Prometheus → Grafana
```

## Tech Stack

- **Python 3.11 + FastAPI** — REST API serving
- **implicit** — ALS (Alternating Least Squares) collaborative filtering
- **lightfm** — LightFM hybrid recommendation model
- **Feast** — Feature store for online/offline features
- **Redis** — Online feature store and caching
- **Prometheus + Grafana** — Monitoring and experiment dashboards
- **Docker** — Containerization
- **k6** — Load testing

## Quick Start (Local)

```bash
# Start all services
docker-compose up -d

# API: http://localhost:8000
# API docs: http://localhost:8000/docs
# Prometheus: http://localhost:9090
# Grafana: http://localhost:3000 (admin/admin)
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/metrics` | Prometheus metrics |
| GET | `/recommend/{user_id}` | Get recommendations for user |
| POST | `/recommend/batch` | Batch recommendations |
| GET | `/experiments` | List active experiments |
| POST | `/experiments` | Create new A/B experiment |
| GET | `/experiments/{exp_id}/results` | Get experiment results |
| POST | `/experiments/{exp_id}/rollback` | Rollback experiment |

## Project Structure

```
recommender-platform/
├── src/                 # Python application
├── feature_store/       # Feast feature definitions
├── models/              # Trained model artifacts
├── monitoring/          # Prometheus + Grafana config
├── k6/                  # Load test scripts
├── docs/                # Architecture, ADRs, DSA
├── tests/               # Unit and integration tests
├── .github/workflows/   # CI/CD pipelines
└── aws-ecs/             # ECS task definition
```

## Definition of Done

- [ ] Live demo accessible via HTTPS
- [ ] Architecture diagram in README
- [ ] System design doc
- [ ] ADRs documenting key decisions
- [ ] DSA analysis
- [ ] Limitations section
- [ ] Load test report
- [ ] Monitoring dashboard
- [ ] CI/CD deploys
- [ ] Blog post

## License

MIT License