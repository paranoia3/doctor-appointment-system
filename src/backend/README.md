# Backend

Django + DRF. REST API /api/v1/, Celery, Channels (planned).

## Proof of concept: booking protection (PA2, component F)

Apps: `catalog` (Doctor), `booking` (Appointment with PostgreSQL exclusion constraint, Redis hold, row lock). Report: [`docs/pa2/06-poc-report.md`](../../docs/pa2/06-poc-report.md).

Only Docker is needed (Windows, macOS or Linux):

```bash
cd src/backend
docker compose -f docker-compose.poc.yml build
docker compose -f docker-compose.poc.yml run --rm app python -m pytest --cov=booking --cov=catalog   # 19 tests, 5 to 20 seconds
docker compose -f docker-compose.poc.yml run --rm app python experiments/e2_concurrency.py           # E2, about 1 minute
docker compose -f docker-compose.poc.yml down
```

If the baseline configuration (constraint only) meets a deadlock, one run of the experiment takes about 1.5 minutes longer.

Without Docker: Linux, Python 3.12, PostgreSQL 16 with `max_connections` of 200 (the tests open more than 100 connections) and Redis. The experiment uses gunicorn, which does not work on Windows.

Environment variables: `POSTGRES_HOST`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `REDIS_URL`, `BOOKING_HOLD` (1/0), `BOOKING_LOCK` (1/0).
