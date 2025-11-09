# Civic Data Platform

An end-to-end civic intelligence stack that ingests public safety datasets, normalises and enriches them, and presents dashboards and APIs for exploration.

## Features

- **Data ingestion** for FBI Crime Data, municipal RSS feeds, and judiciary filings with deduplication and enrichment.
- **Unified schema** stored in PostgreSQL with latitude/longitude enrichment and keyword tagging.
- **FastAPI backend** exposing REST and GraphQL interfaces with filtering, search, and optional API key protection.
- **React frontend** delivering responsive dashboards, map/list views, bookmarking-ready detail pages, and alert subscription UI.
- **Automation** through APScheduler jobs, pytest suites, CI workflow, and Docker-based deployment scaffolding.

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 20+
- Docker (optional for containerised setup)

### Local Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### Local Frontend

```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:5173` to view the dashboard. The app expects the backend running at `http://localhost:8000`.

### Docker Compose

```bash
cd infrastructure
docker compose up --build
```

## Testing

```bash
cd backend
pytest
```

Frontend build verification:

```bash
cd frontend
npm install
npm run build
```

## CI/CD

GitHub Actions workflow (`.github/workflows/ci.yml`) runs backend tests and frontend build checks on every push.

## Monitoring & Alerts

- Scheduler logs pipeline errors and continues processing other sources.
- Health check at `/healthz` for uptime monitoring.
- Extendable notification hooks in `services/ingestion_service.py` for paging/alerts.

## Data Source Compliance

See [docs/data_sources.md](docs/data_sources.md) for licensing and rate-limit guidance across FBI, municipal, and judiciary providers.
