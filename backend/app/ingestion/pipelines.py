"""Concrete ingestion pipelines for supported sources."""
from __future__ import annotations

import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Iterable

from .base import BaseIngestor
from ..models import ItemType

logger = logging.getLogger(__name__)
DATA_DIR = Path(__file__).resolve().parent / "data"


class FBICrimeDataIngestor(BaseIngestor):
    source = "fbi_crime_data"
    item_type = ItemType.INCIDENT_REPORT

    def fetch(self) -> Iterable[dict]:
        sample_path = DATA_DIR / "fbi_sample.json"
        with sample_path.open("r", encoding="utf-8") as handle:
            yield from json.load(handle)

    def normalise(self, item: dict) -> dict:
        return {
            "external_id": item["incident_id"],
            "title": f"{item['offense']} reported",
            "summary": item.get("summary"),
            "city": item.get("city"),
            "state": item.get("state"),
            "offense_type": item.get("offense"),
            "occurred_at": item.get("incident_date"),
            "latitude": item.get("latitude"),
            "longitude": item.get("longitude"),
            "raw": item,
        }


class CityNewsIngestor(BaseIngestor):
    source = "san_francisco_news"
    item_type = ItemType.NEWS

    def fetch(self) -> Iterable[dict]:
        with (DATA_DIR / "city_news_sample.json").open("r", encoding="utf-8") as handle:
            yield from json.load(handle)

    def normalise(self, item: dict) -> dict:
        return {
            "external_id": item["id"],
            "title": item["headline"],
            "summary": item.get("body"),
            "city": item.get("city"),
            "state": item.get("state"),
            "occurred_at": item.get("published_at"),
            "raw": item,
        }


class JudiciaryIngestor(BaseIngestor):
    source = "us_district_courts"
    item_type = ItemType.CASE_FILING

    def fetch(self) -> Iterable[dict]:
        with (DATA_DIR / "pacer_sample.json").open("r", encoding="utf-8") as handle:
            yield from json.load(handle)

    def normalise(self, item: dict) -> dict:
        return {
            "external_id": item["case_number"],
            "title": item["title"],
            "summary": item.get("summary"),
            "city": item.get("city"),
            "state": item.get("state"),
            "occurred_at": item.get("filed_at"),
            "raw": item,
        }


PIPELINES = [FBICrimeDataIngestor(), CityNewsIngestor(), JudiciaryIngestor()]


__all__ = [
    "PIPELINES",
    "FBICrimeDataIngestor",
    "CityNewsIngestor",
    "JudiciaryIngestor",
]
