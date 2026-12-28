# recommender-platform — System Design

## Overview

Recommendation A/B Testing Platform serving collaborative filtering recommendations via REST API. Features ALS and LightFM models, Feast feature store, A/B testing framework with statistical significance guardrails, and gradual rollout (1% → 100%).

## C4 Context Diagram

```mermaid
graph TD
    User((User / App)) -->|Request recommendations| API[FastAPI API]
    API -->|Assign variant| ABTest[A/B Testing Service]
    API -->|Get features| FeatureStore[(Feature Store / Redis)]
    API -->|Generate recommendations| Model[Model Registry]
    Model -->|ALS| ALS[(ALS Model)]
    Model -->|LightFM| LightFM[(LightFM Model)]
    Model -->|Popular| Popular[(Popularity Model)]
    ABTest -->|Variant decision| Model
    API -->|Metrics| Prometheus[(Prometheus)]
    Prometheus -->|Dashboards| Grafana[Grafana Cloud]
    Cron[GitHub Actions Cron] -->|Retrain| Train[Retraining Pipeline]
    Train -->|Save models| ModelStore[(Model Store / S3)]
```

## C4 Container Diagram

```mermaid
graph TD
    subgraph Client
        Client[Web / Mobile App]
    end

    subgraph API Layer ["API Layer (Docker)"]
        FastAPI[FastAPI Application]
        Router[API Router]
        Middleware[Metrics Middleware]
    end

    subgraph Recommendation Engine
        ModelRegistry[Model Registry]
        ALSModel[ALS Model]
        LightFMModel[LightFM Model]
        PopularModel[Popularity Model]
    end

    subgraph A/B Testing
        Assignment[Assignment Service<br/>Consistent Hashing]
        Experiment[Experiment Service<br/>SPRT Testing]
    end

    subgraph Data Layer
        Redis[(Redis / Feature Store)]
        ModelVol[(Model Artifacts)]
    end

    subgraph Observability
        Prometheus[Prometheus]
        Grafana[Grafana Cloud]
    end

    Client -->|HTTPS| FastAPI
    FastAPI --> Router
    Router --> Middleware
    FastAPI --> ModelRegistry
    ModelRegistry --> ALSModel
    ModelRegistry --> LightFMModel
    ModelRegistry --> PopularModel
    FastAPI --> Assignment
    FastAPI --> Experiment
    Assignment --> Redis
    Experiment --> Redis
    FastAPI -->|Metrics| Prometheus
    Prometheus -->|Dashboards| Grafana
```

## Component Diagram — A/B Testing Flow

```mermaid
flowchart TD
    Start([User Request]) --> Hash[Hash user_id + experiment]
    Hash --> Bucket[Map to variant bucket]
    Bucket --> ModelSelect[Select model based on variant]
    ModelSelect --> Features[Fetch user features from Redis]
    Features --> Generate[Generate recommendations]
    Generate --> Track[Track metrics (CTR, latency)]
    Track --> Respond[Return recommendations]
    Respond --> End([Response])
```

## Component Diagram — SPRT Statistical Testing

```mermaid
flowchart TD
    Start([Experiment Data]) --> Collect[Collect conversions per variant]
    Collect --> LLR[Compute log-likelihood ratio]
    LLR --> Check{Check boundaries}
    Check -->|Below lower| Accept[Accept H0 — no difference]
    Check -->|Above upper| Reject[Reject H0 — significant difference]
    Check -->|Between| Continue[Continue experiment]
    Accept --> End([Stop experiment])
    Reject --> Declare[Declare winner]
    Continue --> Wait[Collect more data]
    Wait --> Collect
```

## Tradeoffs

| Decision | Rationale | Alternative Considered |
|----------|-----------|----------------------|
| ALS + LightFM hybrid | ALS for explicit ratings, LightFM for implicit feedback | Single model (less flexible) |
| Feast feature store | Unified online/offline feature layer | Direct DB queries (higher latency) |
| Redis online store | Sub-millisecond feature lookup | In-memory (no persistence) |
| Sticky bucket assignment | Consistent variant per user | Random assignment (user sees different variants) |
| SPRT testing | Early stopping with error control | Fixed sample size (slower decisions) |
| FastAPI | Async, automatic docs, production-ready | Flask/Django (heavier) |
| Docker + Render | Simple deployment, free tier | AWS ECS (more control, higher cost) |

## Data Flow

1. **User requests recommendations** via `GET /recommend/{user_id}`
2. **API assigns variant** using sticky bucket hashing (consistent per user)
3. **Model selected** based on variant (ALS = control, LightFM = treatment)
4. **User features fetched** from Redis feature store
5. **Recommendations generated** by selected model
6. **Metrics tracked** (CTR, latency, model used, variant)
7. **Response returned** with recommendations and metadata
8. **Experiment results computed** using SPRT for statistical significance

## Scalability

- API: Horizontal pod autoscaling on CPU > 70%
- Redis: ElastiCache with automatic failover
- Models: Loaded in memory per container; can be sharded by model type
- Feature store: Redis cluster for production scale

## Security

- API keys for production endpoints
- Rate limiting per API key
- Network policies restrict inter-service communication
- TLS encryption in transit