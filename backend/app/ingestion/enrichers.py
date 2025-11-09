"""Data enrichment helpers."""
from __future__ import annotations

from datetime import datetime
from typing import Dict, List

CITY_COORDS: Dict[str, tuple[float, float]] = {
    "new york": (40.7128, -74.0060),
    "los angeles": (34.0522, -118.2437),
    "chicago": (41.8781, -87.6298),
    "washington": (38.9072, -77.0369),
    "san francisco": (37.7749, -122.4194),
}

KEYWORD_TAGS: Dict[str, List[str]] = {
    "burglary": ["property-crime"],
    "assault": ["violent-crime"],
    "fraud": ["financial"],
    "corruption": ["public-integrity"],
}


def enrich_item(item: dict) -> dict:
    """Enrich payload with coordinates and tags."""

    city = item.get("city")
    if city and (coords := CITY_COORDS.get(city.lower())):
        item.setdefault("latitude", coords[0])
        item.setdefault("longitude", coords[1])

    summary = " ".join(filter(None, [item.get("title"), item.get("summary", "")])).lower()
    tags: set[str] = set(item.get("tags") or [])
    for keyword, mapped_tags in KEYWORD_TAGS.items():
        if keyword in summary:
            tags.update(mapped_tags)
    if tags:
        item["tags"] = sorted(tags)

    if occurred := item.get("occurred_at"):
        if isinstance(occurred, str):
            try:
                item["occurred_at"] = datetime.fromisoformat(occurred)
            except ValueError:
                pass

    return item


__all__ = ["enrich_item"]
