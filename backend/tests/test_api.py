from __future__ import annotations

import os
from pathlib import Path

os.environ["DATABASE_URL"] = "sqlite+pysqlite:///./civic_data_test.db"

from fastapi.testclient import TestClient

from app.config import get_settings

get_settings.cache_clear()
from app import db
from app.ingestion.pipelines import PIPELINES
from app.main import app
from app.services.ingestion_service import run_all_pipelines

TEST_DB_PATH = Path("civic_data_test.db")

settings = get_settings()
settings.database_url = settings.test_database_url
settings.ingestion_enabled = False
if TEST_DB_PATH.exists():
    TEST_DB_PATH.unlink()
db._engine = None  # type: ignore[attr-defined]
db._SessionLocal = None  # type: ignore[attr-defined]
db.SessionLocal = db.get_session_factory()
db.init_db()
run_all_pipelines(PIPELINES)
client = TestClient(app)


def test_list_items_endpoint():
    response = client.get("/api/items")
    assert response.status_code == 200
    payload = response.json()
    assert payload["total"] >= 1
    assert len(payload["items"]) >= 1


def test_search_endpoint_filters_by_query():
    response = client.get("/api/search", params={"q": "burglary"})
    assert response.status_code == 200
    payload = response.json()
    assert any("burglary" in item["title"].lower() for item in payload["items"])
