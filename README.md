# Feature Cache Operations Hub

Realtime ML systems need a control room for cache health, feature freshness, and failover readiness.

Inspired by [microsoft/garnet](https://github.com/microsoft/garnet).

## What is included

- Production-style FastAPI app scaffold
- 3D GitHub Pages landing page
- Upstream issue and pull request review memo
- Docker, Compose, CI, and smoke test

## Run locally

```bash
pip install -r requirements.txt
uvicorn src.app.main:app --reload
```

## Pages target

`https://r-behera.github.io/feature-cache-operations-hub/`
