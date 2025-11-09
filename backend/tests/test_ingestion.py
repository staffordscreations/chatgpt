from __future__ import annotations

import os
from pathlib import Path

os.environ["DATABASE_URL"] = "sqlite+pysqlite:///./civic_data_test.db"

from app.config import get_settings

get_settings.cache_clear()
from app import db
from app.ingestion.pipelines import PIPELINES
from app.services.ingestion_service import run_all_pipelines

TEST_DB_PATH = Path("civic_data_test.db")


def setup_module(module):
    settings = get_settings()
    settings.database_url = settings.test_database_url
    if TEST_DB_PATH.exists():
        TEST_DB_PATH.unlink()
    db._engine = None  # type: ignore[attr-defined]
    db._SessionLocal = None  # type: ignore[attr-defined]
    db.SessionLocal = db.get_session_factory()
    db.init_db()


def teardown_module(module):
    db.SessionLocal.remove()
    engine = db.get_session_factory().bind
    engine.dispose()
    if TEST_DB_PATH.exists():
        TEST_DB_PATH.unlink()


def test_run_all_pipelines_populates_items():
    count = run_all_pipelines(PIPELINES)
    assert count == 4
    second = run_all_pipelines(PIPELINES)
    assert second == 0
