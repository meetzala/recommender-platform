# Contributing to recommender-platform

## Setup

1. Fork the repository
2. Clone: `git clone https://github.com/meetzala/recommender-platform.git`
3. Start local stack: `docker-compose up -d`
4. Install Python deps: `pip install -r requirements.txt`
5. Run API: `uvicorn src.main:app --port 8000`

## Testing

```bash
pytest tests/ -v
k6 run k6/load-test.js
```

## Pull Request Process

1. Ensure all tests pass
2. Update README if changing API
3. Add ADR for architectural changes
4. Update Limitations if behavior changes
5. Submit PR with clear description