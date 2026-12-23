# ai

The AI service. Module 1 checks words live; Module 2 checks tajweed. Built with Python 3.12 and FastAPI, and deployed to Cloud Run.

Part of [Tagwuid](https://github.com/Tagwuid). How we work: [CONTRIBUTING](https://github.com/Tagwuid/.github/blob/main/CONTRIBUTING.md).

## Status

Skeleton with fake results for both modules. Health endpoints are live; model-backed checks are not implemented yet.
The service defaults to fake mode and requires no secrets to run. Selecting real mode with `TAGWUID_AI_MODE=real` fails at startup unless `HF_TOKEN` is set.

## Run locally

```sh
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Deploy to Cloud Run

Use Python 3.12 and start the service with:

```sh
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

Configure the Cloud Run health check to use `/health/ready`.

## Test

```sh
pip install -r requirements-dev.txt
pytest
```

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/health/live` | Liveness check; returns 200 while the service is running. |
| GET | `/health/ready` | Readiness check for the model and modules. |
| GET | `/health` | Alias for `/health/ready`. |
| WebSocket | `/v1/live` | Module 1 live word checks (fake results). |
| POST | `/v1/analyze` | Queue a Module 2 tajweed analysis (fake result). |
| GET | `/v1/jobs/{job_id}` | Retrieve a completed analysis result. |
